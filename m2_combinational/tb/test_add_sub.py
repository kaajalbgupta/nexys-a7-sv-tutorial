"""Tests for add_sub.sv: ADD and SUB, each at WIDTH 4 and 8.

Predict the waveform before running: with WIDTH=8 and ADD, what is y for
a=0x80, b=0x01? With SUB, for a=0x00, b=0x01? (Write both in hex.)
"""
import itertools
import os
import random

import cocotb
import pytest

from tbhelpers import as_signed, run_sim, settle


def to_signed(x: int, n: int) -> int:
    return x - (1 << n) if x & (1 << (n - 1)) else x


@cocotb.test()
async def arithmetic(dut):
    w = len(dut.a)
    op = os.environ["SELECTOR"]
    lo, hi = -(1 << (w - 1)), (1 << (w - 1)) - 1
    if w <= 4:
        pairs = list(itertools.product(range(lo, hi + 1), repeat=2))
    else:
        corners = [lo, lo + 1, -1, 0, 1, hi - 1, hi]
        pairs = list(itertools.product(corners, repeat=2))
        pairs += [(random.randint(lo, hi), random.randint(lo, hi)) for _ in range(1000)]
    for a, b in pairs:
        dut.a.value = a & ((1 << w) - 1)
        dut.b.value = b & ((1 << w) - 1)
        await settle()
        want = a + b if op == "ADD" else a - b
        got = as_signed(dut.y)
        assert got == want, f"{a} {'+' if op == 'ADD' else '-'} {b}: y={got}, want {want}"


@pytest.mark.parametrize("selector", ["ADD", "SUB"])
@pytest.mark.parametrize("width", [4, 8])
def test_add_sub(selector, width):
    run_sim(__file__, "add_sub", ["rtl/add_sub.sv"],
            parameters={"WIDTH": width, "SELECTOR": f'"{selector}"'},
            env={"SELECTOR": selector})
