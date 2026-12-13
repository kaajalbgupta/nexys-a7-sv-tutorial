"""Tests for mult.sv at WIDTH 4 and 8.

Predict the waveform before running: with WIDTH=8, what is y for
a = b = 0xFF? How many bits does that need?
"""
import itertools
import random

import cocotb
import pytest

from tbhelpers import as_int, run_sim, settle


@cocotb.test()
async def products(dut):
    w = len(dut.a)
    mask = (1 << w) - 1
    if w <= 4:
        pairs = list(itertools.product(range(1 << w), repeat=2))
    else:
        corners = [0, 1, 2, mask - 1, mask, 1 << (w - 1)]
        pairs = list(itertools.product(corners, repeat=2))
        pairs += [(random.getrandbits(w), random.getrandbits(w)) for _ in range(1000)]
    for a, b in pairs:
        dut.a.value, dut.b.value = a, b
        await settle()
        got = as_int(dut.y)
        assert got == a * b, f"{a:#x} * {b:#x}: y={got:#x}, want {a * b:#x}"


@pytest.mark.parametrize("width", [4, 8])
def test_mult(width):
    run_sim(__file__, "mult", ["rtl/mult.sv"], parameters={"WIDTH": width})
