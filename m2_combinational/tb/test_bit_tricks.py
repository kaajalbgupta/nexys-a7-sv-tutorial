"""Tests for bit_tricks.sv.

Predict the waveform: drive a = 0x00, 0x7F, 0x80, 0xFF in that order. For each
value, write down zext and sext in hex *before* running. Which of the four
values are the interesting ones for sext, and why?
"""
import random

import cocotb

from tbhelpers import as_int, run_sim, settle, todo


def model(a: int) -> dict[str, int]:
    """TODO(task 1): return the expected value of every output for an 8-bit a.
    Python ints are unbounded, so mask your results (e.g. `& 0xFFFF`)."""
    todo("write model() in tb/test_bit_tricks.py")
    return {}


@cocotb.test()
async def smoke(dut):
    dut.a.value = 0x80
    await settle()
    assert as_int(dut.zext) == 0x0080, f"zext(0x80) = {as_int(dut.zext):#06x}"


@cocotb.test()
async def all_inputs(dut):
    # TODO(task 1): there are only 256 inputs, so test every one. Compare
    # every output against model(a), and print the output name and both values
    # in hex in the failure message.
    todo("write all_inputs()")
    random.seed(0)


def test_bit_tricks():
    run_sim(__file__, "bit_tricks", ["rtl/bit_tricks.sv"])
