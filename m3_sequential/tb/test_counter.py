"""Tests for counter.sv (run with WIDTH=4 so wrapping happens quickly).

Predict the waveform: after reset, en=1 for 20 cycles. With WIDTH=4, at which
cycle does count go back to 0? Sketch count as a staircase.
"""
import cocotb
import pytest

from tbhelpers import as_int, mid_cycle, run_sim, setup_clocked, todo


@cocotb.test()
async def smoke_counts(dut):
    dut.en.value = 0
    await setup_clocked(dut)
    dut.en.value = 1
    await mid_cycle(dut.clk, 5)
    assert as_int(dut.count) == 5, f"count = {as_int(dut.count)} after 5 enabled cycles"


@cocotb.test()
async def model_check(dut):
    width = len(dut.count)
    dut.en.value = 0
    await setup_clocked(dut)
    # TODO(task 3): run ~200 cycles with en random (random.getrandbits(1)),
    # and once or twice assert rst for a cycle in the middle. Keep a Python
    # model of the count (remember to wrap at 2**width) and compare every cycle.
    todo(f"write model_check() (count is {width} bits)")


@pytest.mark.parametrize("width", [4])
def test_counter(width):
    run_sim(__file__, "counter", ["rtl/counter.sv"], parameters={"WIDTH": width})
