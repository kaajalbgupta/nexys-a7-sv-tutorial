"""Tests for test_pattern.sv (combinational: drive sx/sy/de, read the colour).

Predict: what colour is pixel sx = 79? sx = 80? sx = 639? What if de = 0?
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
    # TODO(task 2):
    #   - write the expected (r, g, b) for each name in BARS
    #   - check the first pixel, a middle pixel, and the last pixel of each bar
    #     (why those three?)
    #   - check that de = 0 gives black everywhere, e.g. at sx = 0 and sx = 700
    todo("write bars_and_blanking()")


def test_test_pattern():
    run_sim(__file__, "test_pattern", ["rtl/test_pattern.sv"])
