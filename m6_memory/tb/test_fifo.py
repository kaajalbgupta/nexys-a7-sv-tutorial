"""Tests for fifo.sv (WIDTH=8, DEPTH=4).

Predict the waveform before running: from empty, store 0x11 then 0x22 with
out_ready = 0. Draw count, out_valid and out_data for each cycle.
"""
import cocotb

from tbhelpers import as_int, mid_cycle, run_sim, setup_clocked, todo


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


@cocotb.test()
async def fifo_behaviour(dut):
    await start(dut)
    todo("task 4: agree the test cases for the FIFO first")


def test_fifo():
    run_sim(__file__, "fifo", ["rtl/fifo.sv"], parameters={"WIDTH": 8, "DEPTH": 4})
