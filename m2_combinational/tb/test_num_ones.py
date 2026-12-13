"""Tests for num_ones.sv at WIDTH 16 and 5.

Predict the waveform before running: how many bits does count need at
WIDTH=16? At WIDTH=15? At WIDTH=5?
"""
import random

import cocotb
import pytest

from tbhelpers import as_int, run_sim, settle


@cocotb.test()
async def counts(dut):
    width = len(dut.bits)
    if width <= 10:
        xs = list(range(1 << width))
    else:
        # one value per possible count, plus random ones
        xs = [(1 << k) - 1 for k in range(width + 1)] + [random.getrandbits(width) for _ in range(2000)]
    # end with 0 after non-zero inputs, to catch a latched (unassigned) output
    for x in xs + [0]:
        dut.bits.value = x
        await settle()
        got, want = as_int(dut.count), bin(x).count("1")
        assert got == want, f"bits={x:0{width}b}: count={got}, want {want}"


@pytest.mark.parametrize("width", [16, 5])
def test_num_ones(width):
    run_sim(__file__, "num_ones", ["rtl/num_ones.sv"], parameters={"WIDTH": width})
