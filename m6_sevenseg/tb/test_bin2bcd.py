"""Tests for bin2bcd.sv.

Predict: what are the 20 output bits, in hex, for bin = 255? For 65535?
(Hint: in BCD, the hex digits read like the decimal number.)
"""
import random

import cocotb

from tbhelpers import as_int, run_sim, settle, todo


@cocotb.test()
async def smoke_255(dut):
    dut.bin.value = 255
    await settle()
    assert as_int(dut.bcd) == 0x00255, f"bin2bcd(255) = {as_int(dut.bcd):05x}"


@cocotb.test()
async def corners_and_random(dut):
    # TODO(task 2): check corner cases (0, 9, 10, 99, 100, 65535, and the
    # values just around each power of ten) plus ~2000 random inputs. The
    # expected value is easy to build from Python's str(n): how?
    todo("write corners_and_random()")
    random.seed(0)


def test_bin2bcd():
    run_sim(__file__, "bin2bcd", ["rtl/bin2bcd.sv"])
