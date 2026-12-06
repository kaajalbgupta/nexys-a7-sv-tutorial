"""Tests for tilt_to_velocity.sv (SHIFT=3, DEADZONE=8).

Predict: vel_x for accel_x = 0, 7, 8, 15, 16, 63, 127, -8, -9, -128.
"""
import cocotb

from tbhelpers import as_signed, run_sim, settle, todo


async def vel(dut, ax: int, ay: int = 0) -> tuple[int, int]:
    dut.accel_x.value = ax & 0xFF
    dut.accel_y.value = ay & 0xFF
    await settle()
    return as_signed(dut.vel_x), as_signed(dut.vel_y)


@cocotb.test()
async def smoke_extremes(dut):
    v = await vel(dut, 127, -128)
    assert v == (7, -8), f"accel (127, -128) -> vel {v}, want (7, -8)"


@cocotb.test()
async def all_inputs(dut):
    # TODO(task 3): a Python model (careful: Python's >> on negative ints is
    # already arithmetic, i.e. floor division) and all 256 values on each axis.
    todo("write all_inputs()")


def test_tilt_to_velocity():
    run_sim(__file__, "tilt_to_velocity", ["rtl/tilt_to_velocity.sv"])
