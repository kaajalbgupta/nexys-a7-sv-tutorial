"""Tests for button_pipeline.sv (STABLE_CYCLES=16).

Predict before running: how many press pulses do 5 bouncy presses give
with bypass=0, and with bypass=1?
"""
import random

import cocotb

from bouncy import PulseCounter, bouncy_press, clean_press
from tbhelpers import run_sim, setup_clocked, todo


@cocotb.test()
async def smoke_clean_presses(dut):
    dut.btn_async.value = 0
    dut.bypass.value = 0
    await setup_clocked(dut)
    presses = PulseCounter(dut.clk, dut.press)
    for _ in range(5):
        await clean_press(dut.btn_async)
    assert presses.count == 5, f"5 clean presses -> {presses.count} press pulses"


@cocotb.test()
async def bouncy_presses(dut):
    dut.btn_async.value = 0
    dut.bypass.value = 0
    await setup_clocked(dut)
    presses = PulseCounter(dut.clk, dut.press)
    for i in range(5):
        await bouncy_press(dut.btn_async, rng=random.Random(100 + i))
    todo(f"task 4: check the press count, with and without bypass (got {presses.count})")


def test_button_pipeline():
    run_sim(__file__, "button_pipeline",
            ["rtl/sync2.sv", "rtl/debounce.sv", "rtl/rise_detect.sv", "rtl/button_pipeline.sv"],
            parameters={"STABLE_CYCLES": 16})
