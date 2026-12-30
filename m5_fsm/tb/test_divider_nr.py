"""Tests for divider_nr.sv at BITS 8 and 16.

Predict the waveform before running: with BITS=8, dividend=7, divisor=2,
how many cycles from start to done? What are quotient and remainder?
"""
import random

import cocotb
import pytest

from tbhelpers import as_int, mid_cycle, run_sim, setup_clocked


async def divide(dut, a: int, b: int) -> tuple[int, int, int]:
    """Start one division and wait for done. Returns (quotient, remainder, cycles)."""
    bits = len(dut.dividend)
    dut.dividend.value, dut.divisor.value = a, b
    dut.start.value = 1
    await mid_cycle(dut.clk)
    dut.start.value = 0
    limit = 4 * bits + 4
    for cycles in range(1, limit + 1):
        if as_int(dut.done):
            q, r = as_int(dut.quotient), as_int(dut.remainder)
            await mid_cycle(dut.clk)
            assert as_int(dut.done) == 0, f"{a} / {b}: done stayed high for more than one cycle"
            # the result is held after done
            for _ in range(2):
                assert (as_int(dut.quotient), as_int(dut.remainder)) == (q, r), \
                    f"{a} / {b}: quotient/remainder changed after done"
                await mid_cycle(dut.clk)
            return q, r, cycles
        await mid_cycle(dut.clk)
    raise AssertionError(f"{a} / {b}: no done within {limit} cycles of start")


@cocotb.test()
async def divides(dut):
    bits = len(dut.dividend)
    mask = (1 << bits) - 1
    dut.start.value = 0
    dut.dividend.value = dut.divisor.value = 0
    await setup_clocked(dut)
    corners = [0, 1, 2, 3, mask - 1, mask, 1 << (bits - 1), (1 << (bits - 1)) - 1]
    pairs = [(a, b) for a in corners for b in corners if b]
    pairs += [(random.getrandbits(bits), random.randint(1, mask)) for _ in range(300)]
    pairs += [(random.getrandbits(bits), random.randint(1, 15)) for _ in range(100)]
    for a, b in pairs:
        q, r, _ = await divide(dut, a, b)
        assert (q, r) == (a // b, a % b), \
            f"{a} / {b}: quotient={q} remainder={r}, want {a // b} and {a % b}"


@cocotb.test()
async def divide_by_zero_finishes(dut):
    dut.start.value = 0
    dut.dividend.value = dut.divisor.value = 0
    await setup_clocked(dut)
    await divide(dut, 123, 0)            # any result, but done must come
    q, r, _ = await divide(dut, 100, 7)  # and the divider still works afterwards
    assert (q, r) == (14, 2), f"after a divide by 0, 100 / 7 gave {q} r {r}"


async def pulse_start(dut, a: int, b: int) -> None:
    """Give start for one cycle. Returns in the first cycle of the division."""
    dut.dividend.value, dut.divisor.value = a, b
    dut.start.value = 1
    await mid_cycle(dut.clk)
    dut.start.value = 0


async def wait_done(dut, what: str) -> tuple[int, int]:
    """Wait for done. Returns (quotient, remainder), still in the done cycle."""
    limit = 4 * len(dut.dividend) + 4
    for _ in range(limit):
        if as_int(dut.done):
            return as_int(dut.quotient), as_int(dut.remainder)
        await mid_cycle(dut.clk)
    raise AssertionError(f"{what}: no done within {limit} cycles")


async def reset_idle(dut) -> None:
    dut.start.value = 0
    dut.dividend.value = dut.divisor.value = 0
    await setup_clocked(dut)


@cocotb.test()
async def start_while_running_is_ignored(dut):
    """An extra start, at every point in the division, doesn't disturb it."""
    await reset_idle(dut)
    bits = len(dut.dividend)
    for when in range(bits):
        await pulse_start(dut, 100, 7)
        await mid_cycle(dut.clk, when)
        assert as_int(dut.done) == 0, f"done already high {when + 1} cycles after start"
        # Only dividend changes: divisor has to stay steady during a division.
        await pulse_start(dut, 55, 7)
        dut.dividend.value = 100
        got = await wait_done(dut, f"extra start {when + 1} cycles in")
        assert got == (14, 2), f"100 / 7 with an extra start {when + 1} cycles in: got {got}, want (14, 2)"
        await mid_cycle(dut.clk)


@cocotb.test()
async def reset_cancels_a_division(dut):
    """After rst mid-division there's no done, and the next division is correct."""
    await reset_idle(dut)
    bits = len(dut.dividend)
    for when in range(bits):
        await pulse_start(dut, 100, 7)
        await mid_cycle(dut.clk, when)
        dut.rst.value = 1
        await mid_cycle(dut.clk)
        dut.rst.value = 0
        for cycle in range(4 * bits + 4):
            assert as_int(dut.done) == 0, f"rst {when + 1} cycles in, but done came {cycle} cycles later"
            await mid_cycle(dut.clk)
        await pulse_start(dut, 50, 8)
        got = await wait_done(dut, "first division after rst")
        assert got == (6, 2), f"50 / 8 after rst {when + 1} cycles into a division: got {got}, want (6, 2)"
        await mid_cycle(dut.clk)


@cocotb.test()
async def reset_beats_start(dut):
    """With rst and start in the same cycle, no division starts."""
    await reset_idle(dut)
    bits = len(dut.dividend)
    for busy in (False, True):          # from idle, then in the middle of a division
        state = "mid-division" if busy else "idle"
        if busy:
            await pulse_start(dut, 100, 7)
            await mid_cycle(dut.clk, bits // 2)
        dut.rst.value = 1
        await pulse_start(dut, 50, 8)
        dut.rst.value = 0
        for cycle in range(4 * bits + 4):
            assert as_int(dut.done) == 0, f"rst and start together ({state}): done came {cycle} cycles later"
            await mid_cycle(dut.clk)
        await pulse_start(dut, 50, 8)
        got = await wait_done(dut, f"division after rst and start together ({state})")
        assert got == (6, 2), f"50 / 8 after rst and start together ({state}): got {got}, want (6, 2)"
        await mid_cycle(dut.clk)


@cocotb.test()
async def start_in_the_done_cycle(dut):
    """Each division starts in the cycle where the previous one is done."""
    await reset_idle(dut)
    mask = (1 << len(dut.dividend)) - 1
    pairs = [(100, 7), (0, 1), (mask, 1), (mask, mask), (1, mask)]
    pairs += [(random.randint(0, mask), random.randint(1, mask)) for _ in range(50)]
    for a, b in pairs:
        await pulse_start(dut, a, b)    # from the second pair on, done is 1 here
        assert as_int(dut.done) == 0, f"{a} / {b}: done still high the cycle after start"
        got = await wait_done(dut, f"{a} / {b}, started in the done cycle")
        assert got == (a // b, a % b), f"{a} / {b}, started in the done cycle: got {got}, want {(a // b, a % b)}"


@cocotb.test()
async def holds_the_result(dut):
    """The result stays for 50 cycles while the inputs change, with no extra done."""
    await reset_idle(dut)
    bits = len(dut.dividend)
    await pulse_start(dut, 100, 7)
    got = await wait_done(dut, "100 / 7")
    assert got == (14, 2), f"100 / 7: got {got}, want (14, 2)"
    for cycle in range(1, 51):
        dut.dividend.value, dut.divisor.value = random.getrandbits(bits), random.getrandbits(bits)
        await mid_cycle(dut.clk)
        now = as_int(dut.quotient), as_int(dut.remainder)
        assert now == (14, 2), f"{cycle} cycles after done the result changed from (14, 2) to {now}"
        assert as_int(dut.done) == 0, f"done high again {cycle} cycles after the first"


@pytest.mark.parametrize("bits", [8, 16])
def test_divider_nr(bits):
    run_sim(__file__, "divider_nr", ["rtl/divider_nr.sv"], parameters={"BITS": bits})
    