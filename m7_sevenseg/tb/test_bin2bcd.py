"""Tests for bin2bcd.sv.

Predict before running: the 20 output bits, in hex, for bin = 255 and 65535.
"""
import cocotb

from tbhelpers import as_int, run_sim, settle, todo


@cocotb.test()
async def smoke_255(dut):
    dut.bin.value = 255
    await settle()
    assert as_int(dut.bcd) == 0x00255, f"bin2bcd(255) = {as_int(dut.bcd):05x}"


@cocotb.test()
async def corners_and_random(dut):
    todo("task 2: test bin2bcd")


def test_bin2bcd():
    run_sim(__file__, "bin2bcd", ["rtl/bin2bcd.sv"])
