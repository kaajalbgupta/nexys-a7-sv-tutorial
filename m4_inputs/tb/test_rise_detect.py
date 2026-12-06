"""Tests for rise_detect.sv.

Predict the waveform before running: d is 0 for 3 cycles, 1 for 5, 0 for 2,
1 for 1. Draw pulse.
"""
import cocotb
from cocotb.triggers import RisingEdge

from tbhelpers import mid_cycle, run_sim, setup_clocked, todo
from bouncy import PulseCounter


@cocotb.test()
async def smoke_one_pulse(dut):
    dut.d.value = 0
    await setup_clocked(dut)
    pulses = PulseCounter(dut.clk, dut.pulse)
    # d is driven just after a rising edge, as if it came from a flip-flop
    # (in button_pipeline it comes from the debouncer).
    await RisingEdge(dut.clk)
    dut.d.value = 1
    await mid_cycle(dut.clk, 10)
    assert pulses.count == 1, f"holding d=1 for 10 cycles gave {pulses.count} pulse cycles, want 1"


@cocotb.test()
async def pattern(dut):
    dut.d.value = 0
    await setup_clocked(dut)
    todo("task 3: test the edge detector")


def test_rise_detect():
    run_sim(__file__, "rise_detect", ["rtl/rise_detect.sv"])
