# Module 4: Real-world inputs

## Why

Everything so far assumed that inputs change neatly between clock edges. Real
inputs don't. A button press or a bit from another chip arrives whenever it
likes, which can be just as a flip-flop is sampling. If a flip-flop's input
changes inside its setup/hold window, the flip-flop can go **metastable**: its
output hovers between 0 and 1 for an unpredictable time before settling either
way. Logic that reads that output in the meantime can see 0 in one place and 1
in another. Simulation will never show you this, because simulators don't
model it. You prevent it by design, with a **synchronizer**: two flip-flops in
a row, so the first one gets a whole clock period to settle.

Mechanical buttons add a second problem. They **bounce**: one press looks like
several fast presses for a few milliseconds. A **debouncer** waits for the
signal to be stable before believing it. An **edge detector** then turns "the
button is down" into "the button was just pressed", which is what a counter
needs.

You'll use this input stage (synchronize → debounce → detect edges) for every
button from here on, and the synchronizer again for the UART receiver in
module 7.

## Read / Watch

- **Harris & Harris, chapter 3**: the sections on metastability and
  synchronizers in the timing part of the sequential-logic chapter. This is the
  best short explanation of *why* two flops work and what MTBF means.
- **ZipCPU**:
  - [Some Simple Clock-Domain Crossing Solutions](https://zipcpu.com/blog/2017/10/20/cdc.html):
    the two-flop synchronizer and its rules
  - [How to eliminate button bounces with digital logic](https://zipcpu.com/blog/2017/08/04/debouncing.html)
  - [Lesson 7 of the beginner's tutorial](https://zipcpu.com/tutorial/),
    "Buttons: 2FF synchronizers, and debouncing"
- **HDLBits**:
  [Edgedetect](https://hdlbits.01xz.net/wiki/Edgedetect),
  [Edgedetect2](https://hdlbits.01xz.net/wiki/Edgedetect2),
  [Edgecapture](https://hdlbits.01xz.net/wiki/Edgecapture).
- ***The FPGA Programming Handbook* (2nd ed.)**:
  - chapter 4, "Counting Button Presses", and its
    [counting_buttons](https://github.com/PacktPublishing/The-FPGA-Programming-Handbook-Second-Edition/tree/main/CH4/SystemVerilog/counting_buttons)
    example
  - chapter 11's
    [debounce.sv](https://github.com/PacktPublishing/The-FPGA-Programming-Handbook-Second-Edition/blob/main/CH11/SystemVerilog/hdl/debounce.sv)

  Both are complete solutions; read them afterwards.

## Tasks

1. **Synchronizer** (`rtl/sync2.sv`): implement and test it.
2. **Debouncer** (`rtl/debounce.sv`): implement it. Test it against the
   bouncy button, including its exact timing and glitch rejection.
3. **Edge detector** (`rtl/rise_detect.sv`): implement and test it.
4. **Input stage** (`rtl/button_pipeline.sv`): compose the three, and show
   with a test why the debouncer is needed.
5. **Reset** (`board/m4_top.sv`): give the board a properly synchronized
   reset.
6. **Watch a real button bounce** with the ILA, Vivado's on-chip logic
   analyzer (*The FPGA Programming Handbook*, chapter 4, pp. 134–139). See
   *Using the ILA* below.

## Running the testbench

```
make lint M=m4
make test M=m4                 # or T=sync2, T=debounce, T=rise, T=pipeline
make waves M=m4 T=debounce
```

`tb/bouncy.py` is complete test infrastructure:

- `bouncy_press(sig, ...)` drives a push-button with random contact bounce
  that isn't aligned to the clock.
- `clean_press(sig)` is an ideal press with no bounce.
- `PulseCounter(clk, sig)` records a signal every cycle in the background:
  `.count`, `.rises`, `.falls`, `.history`.

The debouncer and pipeline tests use `STABLE_CYCLES = 16`.

## Check yourself

- In simulation your synchronizer has *exactly* 2 cycles of latency. On real
  hardware, can it ever be 3? Can the output ever be wrong, or only late?
- Why must nothing else in the design read the first flop of the
  synchronizer?
- Your debouncer uses `STABLE_CYCLES = 1_000_000` on the board. What's the
  slowest button-press rate it can still count reliably?
- What are the most common ways to synchronize a signal into a clock
  domain, and which ones can carry a multi-bit value safely? (*The FPGA
  Programming Handbook*, chapter 4.)
- When do you need a debouncer, and when is a synchronizer alone enough?
- The ILA samples `btn_raw` on the 100 MHz clock, but `btn_raw` comes
  straight from the pin. Can the ILA show you metastability? What can it
  show?

## On the board

```
make bit M=m4 && make program M=m4
```

- **BTNC** (centre button): each press adds 1 to the binary count on LED0–LED15.
- **SW0 = 1** bypasses the debouncer.
- **CPU_RESET** clears the count.

## Using the ILA

An ILA is a logic analyzer built into your design: it samples chosen
signals on the design's own clock, stores them in block RAM, and sends
them over JTAG to Vivado for display. `m4_top.sv` already instantiates
one, `ila_m4`, watching four signals: `btn_raw` (the pin), `level`,
`press` and `count`. `board/ila_m4.tcl` describes it (number of probes,
their widths, 4096 samples deep), and `make bit` generates it and writes a
probe file `m4_top.ltx` next to the bitstream.

```
make bit M=m4
make ila M=m4      # programs the board and opens the hardware manager (needs the PC's desktop)
```

In the `hw_ila_1` window:

1. **Trigger:** in *Trigger Setup*, add `btn_raw` and set it to *R* (rising
   edge). Press *Run Trigger* (▶), then press BTNC. The waveform shows
   about 41 µs around the moment the button first closed (4096 samples at
   100 MHz).
2. **Too short?** A bounce can last milliseconds. Turn on *Capture Setup*:
   add `btn_raw` with the condition *B* (either edge), and set *Capture
   mode* to BASIC. Now the ILA stores a sample only when `btn_raw`
   changes, so 4096 samples cover the whole bounce. How many edges does one
   press produce? Over how long?
3. **Compare** with SW0 = 1 (debouncer bypassed): trigger on `press` and
   count how many pulses one physical press gives. Then with SW0 = 0.
4. Does what you saw match `tb/bouncy.py`'s simulated button? If not,
   change the model to match your board.

The ILA isn't free: compare the LUT and flip-flop counts in the build
summary with and without it (comment out the instance and remove
`board/ila_m4.tcl` from `BOARD_SRCS` in `module.mk`). To probe something else, add a probe in `board/ila_m4.tcl` (number and
width) and connect it in `m4_top.sv`. (The book marks signals with
`(* mark_debug *)` instead, but that needs a paid Vivado license; the ILA
IP doesn't.)
