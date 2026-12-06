"""Tests for adder.sv at several widths.

Predict the waveform: with WIDTH=4, drive a=0xF, b=0x1, cin=0. What are sum
and cout? Now cin=1. Write both down, then check in `make waves M=m2 T=WIDTH4`.
"""
import itertools
import random

import cocotb
import pytest

from tbhelpers import as_int, run_sim, settle, todo


@cocotb.test()
async def smoke(dut):
    dut.a.value, dut.b.value, dut.cin.value = 3, 4, 0
    await settle()
    assert as_int(dut.sum) == 7, f"3 + 4 = {as_int(dut.sum)}?"


@cocotb.test()
async def exhaustive_or_random(dut):
    width = len(dut.a)
    if width <= 4:
        vectors = itertools.product(range(2**width), range(2**width), [0, 1])
    else:
        random.seed(width)
        # TODO(task 3): random vectors are good, but which *specific* vectors
        # would you add by hand? Think about where carries are hardest.
        vectors = [(random.getrandbits(width), random.getrandbits(width),
                    random.getrandbits(1)) for _ in range(500)]
    for a, b, cin in vectors:
        dut.a.value, dut.b.value, dut.cin.value = a, b, cin
        await settle()
        # TODO(task 3): compute the expected sum and cout from a + b + cin
        # with Python ints, and assert both.
        todo("check sum and cout in exhaustive_or_random()")


@pytest.mark.parametrize("width", [4, 8, 16])
def test_adder(width):
    run_sim(__file__, "adder", ["rtl/adder.sv"], parameters={"WIDTH": width})
