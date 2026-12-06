"""Tests for sync2.sv.

Predict the waveform before running: d changes at an arbitrary moment between
clock edges. Draw clk, d, both flops and q.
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
    todo("task 1: test the synchronizer's exact latency")


@pytest.mark.parametrize("width", [1, 4])
def test_sync2(width):
    run_sim(__file__, "sync2", ["rtl/sync2.sv"], parameters={"WIDTH": width})
