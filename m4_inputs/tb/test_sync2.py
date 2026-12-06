"""Tests for sync2.sv.

Predict the waveform: d changes from 0 to 1 at a random moment *between* clock
edges. Draw clk, d, the first flop and q. How many rising edges until q is 1?
Could it be one more on real hardware? (In simulation there's no metastability:
what does that tell you about what simulation can and can't prove?)
"""
import cocotb
import pytest
from cocotb.triggers import Timer

from tbhelpers import as_int, mid_cycle, run_sim, start_clock, todo


@cocotb.test()
async def smoke_passes_through(dut):
    dut.d.value = 0
    start_clock(dut.clk)
    await mid_cycle(dut.clk, 3)
    dut.d.value = (1 << len(dut.d)) - 1
    await mid_cycle(dut.clk, 3)
    assert as_int(dut.q) == (1 << len(dut.d)) - 1, "q never followed d"


@cocotb.test()
async def latency_is_two(dut):
    dut.d.value = 0
    start_clock(dut.clk)
    await mid_cycle(dut.clk, 3)
    await Timer(3.7, unit="ns")   # change d at an odd moment, not at mid-cycle
    # TODO(task 1): set d to a new value here, then check q at each of the
    # next three mid-cycles: it must be the old value, the old value, then the
    # new one. Repeat for a few values (for WIDTH=4, try several patterns).
    todo("write latency_is_two()")


@pytest.mark.parametrize("width", [1, 4])
def test_sync2(width):
    run_sim(__file__, "sync2", ["rtl/sync2.sv"], parameters={"WIDTH": width})
