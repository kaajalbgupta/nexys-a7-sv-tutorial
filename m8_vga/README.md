# Module 8: VGA

## Why

VGA is how you get pixels on a screen with nothing but counters and
comparators. The monitor expects a stream of colour values, one per pixel,
with sync pulses marking where each line and each frame begins. Your design
has to decide "what colour is pixel (x, y)" 25 million times a second, with
no time to think. It's a different way of programming:
**racing the beam**. Instead of drawing into a framebuffer, you compute every
pixel just in time.

The Nexys A7's VGA port has a resistor-ladder DAC with **4 bits per
channel**, so 4096 colours. 640×480 at 60 Hz needs a 25.175 MHz pixel clock.
The design here uses a 25 MHz pixel *enable* from the 100 MHz clock (the
module-3 idea), which is close enough for any monitor. (The proper
way to make 25.175 MHz is an MMCM clocking primitive; Project F shows how, and
it's a good follow-up.)

Simulation matters more here than anywhere else. Debugging VGA on a monitor
that just says "no signal" is miserable. `tb/vga_capture.py` decodes your
sync signals into a PNG, so you can see your frame before you plug anything
in.

## Read / Watch

- **Project F**, which covers exactly this:
  - [Beginning FPGA Graphics](https://projectf.io/posts/fpga-graphics/)
  - [Video Timings: VGA, 720p, 1080p](https://projectf.io/posts/video-timings-vga-720p-1080p/)
    (where the 640×480 numbers come from)
  - [Racing the Beam](https://projectf.io/posts/racing-the-beam/)
  - [FPGA Pong](https://projectf.io/posts/fpga-pong/) for motion and
    collision ideas
  - [Display Signals](https://projectf.io/posts/display-signals/)

  Project F puts the blanking interval *before* the active area in some
  posts. This tutorial puts it *after*; the tests define the convention.
- **Nexys A7 reference manual**, the *VGA Port* section (DAC, pins, and
  timing):
  <https://digilent.com/reference/programmable-logic/nexys-a7/reference-manual>
- ***The FPGA Programming Handbook* (2nd ed.)**, chapter 10, "A Better Way to
  Display: VGA". See
  [vga_core.sv](https://github.com/PacktPublishing/The-FPGA-Programming-Handbook-Second-Edition/blob/main/CH10/SystemVerilog/hdl/vga_core.sv)
  (a complete solution, which also uses an MMCM and resolution switching).
- **Harris & Harris**: the chapter on embedded I/O systems has a VGA monitor
  example with timing diagrams.

## Tasks

1. **Timing** (`rtl/vga_timing.sv`): implement it, and test every
   convention in its header at both pixel rates.
2. **Colour bars** (`rtl/test_pattern.sv`): implement and test.
3. **Moving square** (`rtl/moving_square.sv`): implement and test,
   including the edges of the screen.
4. **Put it together** (`rtl/vga_demo.sv`): look at the captured frames,
   then write tests that check them.

## Running the testbench

```
make lint M=m8
make test M=m8                 # or T=timing, T=pattern, T=square, T=demo
make waves M=m8 T=timing
```

`test_vga_timing` uses a tiny 14×8 screen, at one pixel per clock and at
one pixel every 4 clocks. `test_moving_square` uses a 64×48 screen with an
8-pixel square. `test_vga_demo` runs the full 640×480 design at one pixel
per clock; each frame is 420,000 cycles, which takes a few seconds.

`tb/vga_capture.py` is a complete frame grabber. `capture_frame(dut)`
decodes hsync/vsync/de/RGB into a PIL image the way a monitor would, and
raises if the timing is wrong. The captured PNGs are saved next to the
waveform in `build/m8_vga/sim/test_vga_demo/vga_demo-PIX_DIV1/`.

## Check yourself

- Why must the colour outputs be zero during blanking?
- What would you see on screen if the colours and syncs were misaligned by
  one pixel? By 100 pixels?
- How does SystemVerilog evaluate an expression that mixes signed and
  unsigned operands of different widths?

## On the board

```
make bit M=m8 && make program M=m8
```

Connect a VGA monitor (or a VGA-to-HDMI adapter that accepts 640×480).

| Switch | Function |
|---|---|
| SW15 = 0 | colour bars |
| SW15 = 1 | moving square |
| SW0–SW3 | `vel_x` as a signed 4-bit value (try 0001 for +1, 1111 for −1) |
| SW4–SW7 | `vel_y` |

