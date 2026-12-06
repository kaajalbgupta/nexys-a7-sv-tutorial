"""Tests for debounce.sv with STABLE_CYCLES=16 (the board uses 1_000_000).

Predict the waveform: a bouncy press with ~7 blips of up to 6 cycles, held
for 200 cycles, then a bouncy release. Draw d and q. When exactly does q rise,
measured from the *last* bounce on d?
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
    # TODO(task 2): use q_mon.rises and q_mon.falls to assert that q went up
    # exactly once and down exactly once per press (5 of each).
    todo(f"check rises/falls (got {len(q_mon.rises)} rises, {len(q_mon.falls)} falls)")


@cocotb.test()
async def exact_delay_and_glitch_rejection(dut):
    stable = int(dut.STABLE_CYCLES.value)
    dut.d.value = 0
    await setup_clocked(dut)
    # TODO(task 2):
    #   (a) Raise d at mid-cycle, then check q stays 0 for the exact number of
    #       cycles you wrote down in debounce.sv, and is 1 on the next one.
    #   (b) Pulse d high for stable-1 cycles, then low again: q must never rise.
    #   (c) Same for the release direction.
    todo(f"write exact_delay_and_glitch_rejection() (STABLE_CYCLES={stable})")
    await mid_cycle(dut.clk)


def test_debounce():
    run_sim(__file__, "debounce", ["rtl/debounce.sv"], parameters={"STABLE_CYCLES": 16})
