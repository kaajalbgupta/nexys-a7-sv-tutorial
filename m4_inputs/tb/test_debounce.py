"""Tests for debounce.sv with STABLE_CYCLES=16 (the board uses 1_000_000).

Predict the waveform before running: a bouncy press (blips of up to ~6
cycles), held, then a bouncy release. Draw d and q.
"""
import random

import cocotb
from cocotb.triggers import Timer

from bouncy import PulseCounter, bouncy_press, clean_press
from tbhelpers import as_int, mid_cycle, run_sim, setup_clocked, todo


@cocotb.test()
async def smoke_clean_press(dut):
    dut.d.value = 0
    await setup_clocked(dut)
    dut.d.value = 1
    await Timer(1000, unit="ns")
    assert as_int(dut.q) == 1, "q should be 1 after d held 1 for 100 cycles"


@cocotb.test()
async def one_transition_per_edge(dut):
    dut.d.value = 0
    await setup_clocked(dut)
    q_mon = PulseCounter(dut.clk, dut.q)
    for i in range(5):
        await bouncy_press(dut.d, rng=random.Random(i))
    todo(f"task 2: check q's transitions (got {len(q_mon.rises)} rises, {len(q_mon.falls)} falls)")


@cocotb.test()
async def exact_delay_and_glitch_rejection(dut):
    stable = int(dut.STABLE_CYCLES.value)
    dut.d.value = 0
    await setup_clocked(dut)
    todo(f"task 2: test exact timing and glitch rejection (STABLE_CYCLES={stable})")
    await mid_cycle(dut.clk)


def test_debounce():
    run_sim(__file__, "debounce", ["rtl/debounce.sv"], parameters={"STABLE_CYCLES": 16})
