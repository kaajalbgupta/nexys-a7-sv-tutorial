"""Tests for counter.sv (run with WIDTH=4 so wrapping happens quickly).

Predict the waveform before running: after reset, en=1 for 20 cycles. Sketch
count.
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
    # TODO(task 3): about 200 cycles with en random, and rst asserted for a
    # cycle once or twice along the way. Keep a Python model of count (including
    # the wrap) and compare it with the DUT every cycle.
    todo(f"task 3: test the counter (count is {width} bits)")


@pytest.mark.parametrize("width", [4])
def test_counter(width):
    run_sim(__file__, "counter", ["rtl/counter.sv"], parameters={"WIDTH": width})
