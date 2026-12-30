"""Tests for moving_square.sv on a small 64x48 screen with an 8x8 square.

The test drives frame_start itself (one pulse = one frame).
Predict before running: where is the square after reset, and after 10
frames at vel_x = 7?
"""
import cocotb

from tbhelpers import as_int, mid_cycle, run_sim, setup_clocked, todo

H, V, SIZE = 64, 48, 8


async def frames(dut, n: int) -> None:
    """Pulse frame_start n times, with a few idle cycles between."""
    for _ in range(n):
        dut.frame_start.value = 1
        await mid_cycle(dut.clk)
        dut.frame_start.value = 0
        await mid_cycle(dut.clk, 3)


async def reset_dut(dut, vx: int = 0, vy: int = 0):
    dut.frame_start.value = 0
    dut.vel_x.value, dut.vel_y.value = vx, vy
    dut.sx.value, dut.sy.value, dut.de.value = 0, 0, 0
    await setup_clocked(dut)


@cocotb.test()
async def smoke_centred(dut):
    await reset_dut(dut)
    pos = (as_int(dut.pos_x), as_int(dut.pos_y))
    assert pos == ((H - SIZE) // 2, (V - SIZE) // 2), f"after reset pos = {pos}"


@cocotb.test()
async def motion_and_clamping(dut):
    await reset_dut(dut)
    todo("task 3: test motion and clamping")
    await frames(dut, 1)


@cocotb.test()
async def drawing(dut):
    await reset_dut(dut)
    todo("task 3: test the drawing")


def test_moving_square():
    run_sim(__file__, "moving_square", ["rtl/moving_square.sv"],
            parameters={"H_RES": H, "V_RES": V, "SIZE": SIZE})
