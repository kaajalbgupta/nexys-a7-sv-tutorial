"""Tests for fifo.sv (WIDTH=8, DEPTH=4).

Predict the waveform before running: from empty, store 0x11 then 0x22 with
out_ready = 0. Draw count, out_valid and out_data for each cycle.
"""
import random

import cocotb

from tbhelpers import as_int, mid_cycle, run_sim, settle, setup_clocked

DEPTH = 4


async def start(dut):
    dut.in_data.value = dut.in_valid.value = dut.out_ready.value = 0
    await setup_clocked(dut)


async def push(dut, word: int) -> None:
    """Store one word. Fails if the FIFO isn't ready for it."""
    assert as_int(dut.in_ready) == 1, f"in_ready = 0 with count = {as_int(dut.count)}"
    dut.in_data.value, dut.in_valid.value = word, 1
    await mid_cycle(dut.clk)
    dut.in_valid.value = 0


async def pop(dut) -> int:
    """Remove one word and return it. Fails if there isn't one."""
    assert as_int(dut.out_valid) == 1, f"out_valid = 0 with count = {as_int(dut.count)}"
    word = as_int(dut.out_data)
    dut.out_ready.value = 1
    await mid_cycle(dut.clk)
    dut.out_ready.value = 0
    return word


@cocotb.test()
async def smoke_two_words(dut):
    await start(dut)
    await push(dut, 0x11)
    await push(dut, 0x22)
    got = [await pop(dut), await pop(dut)]
    assert got == [0x11, 0x22], f"stored 0x11, 0x22; got back {[hex(w) for w in got]}"


class Checker:
    """Drives one clock cycle at a time and compares every output with a Python list."""

    def __init__(self, dut):
        self.dut = dut
        self.words = []      # what the FIFO should hold, oldest first
        self.history = []    # one line per cycle, shown when a check fails

    async def cycle(self, in_valid=0, data=0, out_ready=0, rst=0) -> None:
        dut = self.dut
        self.history.append(f"rst={rst} in_valid={in_valid} in_data={data:#04x} out_ready={out_ready}"
                            f"  (should hold {[hex(w) for w in self.words]})")
        dut.rst.value, dut.in_valid.value, dut.in_data.value, dut.out_ready.value = rst, in_valid, data, out_ready
        await settle()
        self.check("before the edge")
        store = in_valid and len(self.words) < DEPTH
        remove = out_ready and len(self.words) > 0
        await mid_cycle(dut.clk)
        if remove:
            self.words.pop(0)
        if store:
            self.words.append(data)
        if rst:
            self.words.clear()
        self.check("after the edge")

    def check(self, when: str) -> None:
        dut, n = self.dut, len(self.words)
        got = {name: as_int(getattr(dut, name)) for name in ("count", "in_ready", "out_valid")}
        want = {"count": n, "in_ready": int(n < DEPTH), "out_valid": int(n > 0)}
        if n:                # out_data means nothing while the FIFO is empty
            got["out_data"], want["out_data"] = as_int(dut.out_data), self.words[0]
        wrong = ", ".join(f"{k}={got[k]:#x} want {want[k]:#x}" for k in want if got[k] != want[k])
        lines = "\n".join(f"| {line}" for line in self.history[-8:])
        assert not wrong, f"{wrong} ({when} of the last cycle below)\n{lines}"


async def start_checked(dut, *words: int) -> Checker:
    """Reset, then store the given words."""
    await start(dut)
    fifo = Checker(dut)
    for word in words:
        await fifo.cycle(in_valid=1, data=word)
    return fifo


@cocotb.test()
async def empty_after_reset(dut):
    fifo = await start_checked(dut)
    await fifo.cycle()


@cocotb.test()
async def fill_then_drain(dut):
    fifo = await start_checked(dut, 0x11, 0x22, 0x33, 0x44)
    for _ in range(DEPTH):
        await fifo.cycle(out_ready=1)


@cocotb.test()
async def holds_its_words_while_idle(dut):
    fifo = await start_checked(dut, 0x11, 0x22)
    for _ in range(3):
        await fifo.cycle(data=0xEE)


@cocotb.test()
async def store_while_full_is_ignored(dut):
    fifo = await start_checked(dut, 0x11, 0x22, 0x33, 0x44)
    for _ in range(2):
        await fifo.cycle(in_valid=1, data=0xEE)
    for _ in range(DEPTH):
        await fifo.cycle(out_ready=1)


@cocotb.test()
async def remove_while_empty_is_ignored(dut):
    fifo = await start_checked(dut)
    for _ in range(2):
        await fifo.cycle(out_ready=1)
    await fifo.cycle(in_valid=1, data=0x11)
    await fifo.cycle(out_ready=1)


@cocotb.test()
async def store_and_remove_together(dut):
    """Both sides active every cycle, starting from each possible count."""
    fifo = await start_checked(dut)
    for filled in range(DEPTH + 1):
        await fifo.cycle(rst=1)
        for i in range(filled):
            await fifo.cycle(in_valid=1, data=0x10 + i)
        for i in range(2 * DEPTH + 1):
            await fifo.cycle(in_valid=1, data=0x80 + i, out_ready=1)


@cocotb.test()
async def reset_empties_it(dut):
    """Reset at every count, with every combination of in_valid and out_ready."""
    fifo = await start_checked(dut)
    for filled in range(DEPTH + 1):
        for in_valid in (0, 1):
            for out_ready in (0, 1):
                for i in range(filled):
                    await fifo.cycle(in_valid=1, data=0x20 + i)
                await fifo.cycle(rst=1, in_valid=in_valid, data=0xEE, out_ready=out_ready)
                await fifo.cycle(in_valid=1, data=0x5A)
                await fifo.cycle(out_ready=1)


@cocotb.test()
async def random_traffic(dut):
    """2000 random cycles, alternating between mostly storing and mostly removing."""
    fifo = await start_checked(dut)
    rng = random.Random(1)   # fixed seed: a failure repeats exactly
    seen = set()
    for i in range(2000):
        p_in, p_out = (0.8, 0.3) if (i // 20) % 2 == 0 else (0.3, 0.8)
        in_valid, out_ready = int(rng.random() < p_in), int(rng.random() < p_out)
        rst = int(rng.random() < 0.1)
        seen.add((len(fifo.words), in_valid, out_ready, rst))
        await fifo.cycle(in_valid, rng.randrange(256), out_ready, rst)
    assert len(seen) == (DEPTH + 1) * 8, f"only {len(seen)} of {(DEPTH + 1) * 8} count/input combinations were tried"


def test_fifo():
    run_sim(__file__, "fifo", ["rtl/fifo.sv"], parameters={"WIDTH": 8, "DEPTH": DEPTH})
