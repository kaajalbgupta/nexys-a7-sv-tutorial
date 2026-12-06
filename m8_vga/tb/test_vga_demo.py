"""Full-size 640x480 test of vga_demo.sv, one pixel per clock (PIX_DIV=1).

The frame grabber turns the VGA signals into a PNG in the build directory, so
you can LOOK at your output without a monitor. Each frame is 420,000 clock
cycles; expect this test to take a minute or so.

Predict before running: draw the colour bars, and mark where the square
should be in frame 1 and frame 2 with vel = (+5, +3).
"""
import cocotb

from tbhelpers import run_sim, setup_clocked, todo
from vga_capture import capture_frame, png_path


@cocotb.test(timeout_time=200, timeout_unit="ms")
async def bars_frame(dut):
    dut.mode.value = 0
    dut.vel_x.value, dut.vel_y.value = 0, 0
    await setup_clocked(dut)
    img = await capture_frame(dut)          # raises if the timing is wrong
    path = png_path("bars.png")
    img.save(path)
    dut._log.info(f"saved {path}")
    # TODO(task 4): check pixel colours with img.getpixel((x, y)), which
    # returns 8-bit RGB (4-bit value * 17). Check one pixel in the middle of
    # each bar, and the pixels at x = 79 and x = 80 on some row.
    todo(f"check the colours in {path}")


@cocotb.test(timeout_time=400, timeout_unit="ms")
async def square_moves(dut):
    dut.mode.value = 1
    dut.vel_x.value, dut.vel_y.value = 5, 3
    await setup_clocked(dut)
    f1 = await capture_frame(dut)
    f2 = await capture_frame(dut)
    f1.save(png_path("square_1.png"))
    f2.save(png_path("square_2.png"))
    # TODO(task 4): find the square in each frame (e.g. the bounding box of
    # the pixels equal to the square colour: scan, or use PIL's
    # Image.getbbox on a mask) and check it moved by exactly how much you
    # predicted. Frames captured back-to-back are how many frames apart?
    todo("find and compare the square positions")


def test_vga_demo():
    run_sim(__file__, "vga_demo",
            ["rtl/vga_demo.sv", "rtl/vga_timing.sv", "rtl/test_pattern.sv",
             "rtl/moving_square.sv", "../m3_sequential/rtl/strobe_gen.sv"],
            parameters={"PIX_DIV": 1})
