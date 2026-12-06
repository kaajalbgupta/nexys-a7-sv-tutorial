"""Tests for button_pipeline.sv (STABLE_CYCLES=16).

Predict: 5 bouncy presses with bypass=0 -> how many press pulses? With
bypass=1, roughly how many? Why can't you predict the bypass number exactly?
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
    # TODO(task 4): assert exactly 5 presses. Then set bypass=1, do 5 more
    # bouncy presses, and assert that the count went up by MORE than 5 (this
    # documents why the debouncer exists). Print the number.
    todo(f"check press count (got {presses.count})")


def test_button_pipeline():
    run_sim(__file__, "button_pipeline",
            ["rtl/sync2.sv", "rtl/debounce.sv", "rtl/rise_detect.sv", "rtl/button_pipeline.sv"],
            parameters={"STABLE_CYCLES": 16})
