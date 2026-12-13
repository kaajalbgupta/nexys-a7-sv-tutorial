"""Tests for counter.sv (run with WIDTH=4 so wrapping happens quickly).

Predict the waveform before running: after reset, en=1 for 20 cycles. Sketch
count.
"""
import random

import cocotb
import pytest

from tbhelpers import as_int, mid_cycle, run_sim, setup_clocked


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
    rng = random.Random(7)
    mask = (1 << width) - 1
    model = 0
    saw_wrap = saw_rst = saw_rst_and_en = False
    for cycle in range(200):
        en = int(rng.random() < 0.7)        # mostly counting, so it wraps a lot
        rst = int(rng.random() < 0.05)      # an occasional reset
        dut.en.value = en
        dut.rst.value = rst
        await mid_cycle(dut.clk)
        prev = model
        if rst:
            model = 0                       # reset wins, even with en=1
        elif en:
            model = (model + 1) & mask
        saw_wrap |= bool(en and not rst and prev == mask)
        saw_rst |= bool(rst)
        saw_rst_and_en |= bool(rst and en)
        got = as_int(dut.count)
        assert got == model, (
            f"cycle {cycle}: rst={rst} en={en}, count went {prev} -> {got}, "
            f"expected {model}")
    # Make sure the random run actually covered the interesting cases.
    assert saw_wrap and saw_rst and saw_rst_and_en, (
        f"coverage: wrap={saw_wrap} rst={saw_rst} rst+en={saw_rst_and_en}")


@pytest.mark.parametrize("width", [4])
def test_counter(width):
    run_sim(__file__, "counter", ["rtl/counter.sv"], parameters={"WIDTH": width})
