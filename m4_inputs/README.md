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

7. **Two clock domains** (*The FPGA Programming Handbook*, chapter 4,
   pp. 140–145). The board gets a second clock from an MMCM, and a counter
   in one domain is shown on the LEDs from the other. Carry it across two
   ways, then compare them:
   - `rtl/gray_cdc.sv`: Gray code, for values that count. Work out binary
     → Gray and Gray → binary on paper for 3 bits first.
   - `rtl/handshake_cdc.sv`: a request/acknowledge handshake, for any value.
   - `board/m4_cdc.sv`: give each clock domain its own synchronized reset
     (the same idea as task 5, twice).

   Both tests run the two clocks at unrelated rates and random phase, and
   check by name the `crossing` signal (the bits that cross), to see that
   your design is safe *by construction*. See *Two clock domains* below.

## Running the testbench

```
make lint M=m4
make test M=m4                 # or T=sync2, T=debounce, T=rise, T=pipeline,
                               #    T=gray_cdc, T=handshake_cdc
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
- In `gray_cdc`, why must the Gray value come out of a flip-flop in the
  src domain, rather than straight from the binary → Gray logic?
- `gray_cdc` only works for a value that changes by at most 1 per src_clk
  edge. What goes wrong if the counter could jump by 2? If dst_clk is much
  *slower* than src_clk, does the counter still only move by 1 between
  dst samples? Does that matter?
- In `handshake_cdc`, the bits of `crossing` go to the dst domain with no
  synchronizer at all. Why is that safe? What would break it?
- Roughly how many values per second can each design carry from 100 MHz
  to 65 MHz? Which is faster, and why?
- The book's other option is an asynchronous FIFO. What does it give you
  that neither of these does, and what does it cost?

## On the board

```
make bit M=m4 B=top && make program M=m4 B=top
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
make bit M=m4 B=top
make ila M=m4 B=top   # programs the board and opens the hardware manager (needs the PC's desktop)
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

## Two clock domains

```
make bit M=m4 B=cdc && make program M=m4 B=cdc
```

`board/clk_wiz_m4.tcl` generates an MMCM (Vivado's Clocking Wizard IP) that
makes 100 MHz (`clk_a`) and 65 MHz (`clk_b`) from the board's oscillator.
100 and 65 only line up every 200 ns, so their edges slide past each other
at every possible offset.

- **BTNC** adds 1 to a counter in the 100 MHz domain.
- **LED0–LED15** show that count, read in the 65 MHz domain: through
  `gray_cdc` with **SW15 = 0**, or through `handshake_cdc` with **SW15 = 1**.
- **SW0 = 1** is "turbo": the counter counts every 100 MHz cycle, so the
  crossings carry a new value constantly. The LEDs blur; watch the red ones.
- **LED16 red / LED17 red** latch on if the Gray / handshake output ever
  goes *backwards*, which a counter never does. If either lights, a
  crossing delivered a value that never existed.
- **CPU_RESET** clears everything, red LEDs included.

After the build, two extra reports are in the Vivado build directory:

- `clock_interaction.rpt`: every pair of clocks with paths between them,
  and how those paths are constrained.
- `cdc.rpt`: Vivado's structural check of every crossing. Does it
  recognise your synchronizers? Look up the `ASYNC_REG` attribute and see
  what changes when your `sync2`'s flops have it.

`board/m4_cdc.xdc` ends with two `set_max_delay -datapath_only`
constraints. The comment there explains why: the two MMCM outputs come
from the same source, so Vivado would otherwise time each crossing against
the closest pair of edges, a fraction of a nanosecond.
