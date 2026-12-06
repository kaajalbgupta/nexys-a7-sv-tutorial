"""Tests for moving_square.sv on a small 64x48 screen with an 8x8 square.

The test drives frame_start itself (one pulse = one frame).
Predict: after reset the square is centred. Where is that, exactly, for a
64x48 screen and SIZE 8? With vel_x = 7 per frame, how many frames until it
hits the right edge, and what is pos_x after that?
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
    # TODO(task 3):
    #   (a) vel = (+3, -2): after 1 frame and after 5 frames, check pos
    #   (b) no movement on cycles without frame_start (hold vel, wait 50
    #       cycles, check pos unchanged)
    #   (c) vel_x = +7 for 20 frames: pos_x must stop at exactly H - SIZE
    #   (d) vel_x = -8 for 20 frames: pos_x must stop at exactly 0
    #       (this is the signed-arithmetic trap: -8 as 4 bits is 4'b1000)
    #   (e) same for y
    # A Python model of "add and clamp" makes this short.
    todo("write motion_and_clamping()")
    await frames(dut, 1)


@cocotb.test()
async def drawing(dut):
    await reset_dut(dut)
    # TODO(task 3b): with the square at its reset position, check the colour
    # at the four corners just inside the square, just outside each edge, and
    # with de = 0 (black). Use settle() after driving sx/sy/de.
    todo("write drawing()")


def test_moving_square():
    run_sim(__file__, "moving_square", ["rtl/moving_square.sv"],
            parameters={"H_RES": H, "V_RES": V, "SIZE": SIZE})
