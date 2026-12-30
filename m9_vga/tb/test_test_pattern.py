"""Tests for test_pattern.sv (combinational: drive sx/sy/de, read the colour).

Predict before running: the colour at sx = 0, 79, 80, 639, and with de = 0.
"""
import cocotb

from tbhelpers import as_int, run_sim, settle, todo

BARS = ["white", "yellow", "cyan", "green", "magenta", "red", "blue", "black"]


async def colour_at(dut, sx: int, sy: int = 100, de: int = 1) -> tuple[int, int, int]:
    dut.sx.value, dut.sy.value, dut.de.value = sx, sy, de
    await settle()
    return as_int(dut.r), as_int(dut.g), as_int(dut.b)


@cocotb.test()
async def smoke_first_bar_white(dut):
    rgb = await colour_at(dut, 0)
    assert rgb == (15, 15, 15), f"pixel (0,100) should be white (15,15,15), got {rgb}"


@cocotb.test()
async def bars_and_blanking(dut):
    todo(f"task 2: test the bars ({', '.join(BARS)}) and blanking")


def test_test_pattern():
    run_sim(__file__, "test_pattern", ["rtl/test_pattern.sv"])
