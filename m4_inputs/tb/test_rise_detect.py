"""Tests for rise_detect.sv.

Predict the waveform: d is 0 for 3 cycles, 1 for 5 cycles, 0 for 2, 1 for 1.
How many pulses, and on which cycles? Is the pulse in the same cycle where d
first reads 1, or the next one? (That depends on your design choice.)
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
    # Here d is driven just AFTER a rising edge, the way it would be if it came
    # from a flip-flop (in button_pipeline it comes from the debouncer). That
    # way a combinational pulse lasts a full cycle, just as it would in
    # hardware. Use the same trick in pattern() if you chose a combinational
    # pulse.
    await RisingEdge(dut.clk)
    dut.d.value = 1
    await mid_cycle(dut.clk, 10)
    assert pulses.count == 1, f"holding d=1 for 10 cycles gave {pulses.count} pulse cycles, want 1"


@cocotb.test()
async def pattern(dut):
    dut.d.value = 0
    await setup_clocked(dut)
    # TODO(task 3): drive the pattern from the docstring (and one of your
    # own, e.g. d toggling every cycle). Record pulse each cycle and compare
    # with an expected list you build from your design choice.
    todo("write pattern()")


def test_rise_detect():
    run_sim(__file__, "rise_detect", ["rtl/rise_detect.sv"])
