"""Tests for bit_tricks.sv.

Predict the waveform before running: for a = 0x00, 0x7F, 0x80, 0xFF, write
down zext and sext in hex.
"""
import cocotb

from tbhelpers import as_int, run_sim, settle, todo


@cocotb.test()
async def smoke(dut):
    dut.a.value = 0x80
    await settle()
    assert as_int(dut.zext) == 0x0080, f"zext(0x80) = {as_int(dut.zext):#06x}"


@cocotb.test()
async def all_outputs(dut):
    # TODO(task 1):
    #   - write a Python model that returns all six outputs for a given a
    #   - check every output for all 256 values of a
    #   - print values in hex in the failure messages
    todo("task 1: check every output")


def test_bit_tricks():
    run_sim(__file__, "bit_tricks", ["rtl/bit_tricks.sv"])
