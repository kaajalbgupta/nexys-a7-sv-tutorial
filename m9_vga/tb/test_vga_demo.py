"""Full-size 640x480 test of vga_demo.sv, one pixel per clock (PIX_DIV=1).

The frame grabber turns the VGA signals into a PNG in the build directory, so
you can LOOK at your output without a monitor. Each frame is 420,000 clock
cycles; expect this test to take a minute or so.

Predict before running: where is the square in each captured frame with
vel = (+5, +3)?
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
    # img.getpixel((x, y)) returns 8-bit RGB (the 4-bit value * 17).
    todo(f"task 4: check the captured bars ({path})")


@cocotb.test(timeout_time=400, timeout_unit="ms")
async def square_moves(dut):
    dut.mode.value = 1
    dut.vel_x.value, dut.vel_y.value = 5, 3
    await setup_clocked(dut)
    f1 = await capture_frame(dut)
    f2 = await capture_frame(dut)
    f1.save(png_path("square_1.png"))
    f2.save(png_path("square_2.png"))
    todo("task 4: check the square's movement between the frames")


def test_vga_demo():
    run_sim(__file__, "vga_demo",
            ["rtl/vga_demo.sv", "rtl/vga_timing.sv", "rtl/test_pattern.sv",
             "rtl/moving_square.sv", "../m3_sequential/rtl/strobe_gen.sv"],
            parameters={"PIX_DIV": 1})
