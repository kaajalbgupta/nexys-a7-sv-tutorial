"""Tests for reg_en.sv.

Timing rule (see tbhelpers.mid_cycle): drive inputs and read outputs at the
falling edge; the design acts on the rising edge in between.

Predict the waveform before running: after reset, en=1 and d=0xA5 for one
cycle, then en=0 and d=0x3C for three cycles. Draw clk, en, d and q.
"""
import cocotb

from tbhelpers import as_int, mid_cycle, run_sim, setup_clocked, todo


@cocotb.test()
async def smoke_load(dut):
    dut.en.value = 0
    dut.d.value = 0
    await setup_clocked(dut)            # clock running, reset applied and released
    dut.en.value = 1
    dut.d.value = 0xA5
    await mid_cycle(dut.clk)            # one rising edge happens in here
    assert as_int(dut.q) == 0xA5, f"q = {as_int(dut.q):#x} after loading 0xA5"


@cocotb.test()
async def enable_and_reset(dut):
    dut.en.value = 0
    dut.d.value = 0
    await setup_clocked(dut)
    # TODO(task 1): check, one at a time:
    #   (a) with en = 0, q holds for several cycles while d changes
    #   (b) random loads with en = 1: q follows d one cycle later
    #   (c) rst = 1 clears q, even with en = 1 in the same cycle
    # Keep a Python expected_q and update it once per mid_cycle().
    todo("task 1: test hold, load and reset behaviour")


def test_reg_en():
    run_sim(__file__, "reg_en", ["rtl/reg_en.sv"], parameters={"WIDTH": 8})
