"""Tests for leading_one.sv: every SELECTOR at WIDTH 16, the loop versions
also at WIDTH 5.

Predict the waveform before running: with WIDTH=16, what is pos for
bits = 0x0000, 0x0001, 0x0003, 0x8000 and 0xFFFF?
"""
import os
import random

import cocotb
import pytest

from tbhelpers import as_int, run_sim, settle


def model(x: int) -> int:
    return x.bit_length()   # 1 + index of the highest 1, or 0


def vectors(width: int, one_hot_only: bool) -> list[int]:
    mask = (1 << width) - 1
    one_hot = [0] + [1 << i for i in range(width)]
    if one_hot_only:
        return one_hot
    if width <= 10:
        return list(range(1 << width))
    # every top bit, with random bits below it, plus all-ones and random
    under = [(1 << i) | (random.getrandbits(width) & ((1 << i) - 1)) for i in range(width)]
    return one_hot + under + [mask] + [random.getrandbits(width) for _ in range(2000)]


@cocotb.test()
async def positions(dut):
    width = len(dut.bits)
    # unique case promises synthesis that `bits` is one-hot (or zero): only test that
    one_hot_only = os.environ["SELECTOR"] == "UNIQUE_CASE"
    # end with 0 after non-zero inputs: a design that forgets to assign the
    # output for 0 keeps its old value (a latch), and only this catches it
    for x in vectors(width, one_hot_only) + [0]:
        dut.bits.value = x
        await settle()
        got, want = as_int(dut.pos), model(x)
        assert got == want, f"bits={x:0{width}b}: pos={got}, want {want}"


CONFIGS = [("CASE", 16), ("UNIQUE_CASE", 16), ("DOWN_FOR", 16), ("DOWN_FOR", 5),
           ("UP_FOR", 16), ("UP_FOR", 5)]


@pytest.mark.parametrize("selector,width", CONFIGS)
def test_leading_one(selector, width):
    run_sim(__file__, "leading_one", ["rtl/leading_one.sv"],
            parameters={"WIDTH": width, "SELECTOR": f'"{selector}"'},
            env={"SELECTOR": selector})
