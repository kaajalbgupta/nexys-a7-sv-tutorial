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

`tb/bouncy.py` gives you a simulated push-button (`bouncy_press`) that bounces
at random times not aligned to the clock, plus a `PulseCounter` monitor.
They're complete; your job is to decide what correct behaviour is and assert
it.

1. **Two-flop synchronizer** (`rtl/sync2.sv`, `tb/test_sync2.py`).
   *Purpose:* the one CDC structure you must know by heart, and exact latency
   checking.
2. **Debouncer** (`rtl/debounce.sv`, `tb/test_debounce.py`).
   *Purpose:* a counter used as a timer. Before coding, decide exactly how
   many cycles after the input settles the output should change, then test
   that number, plus glitch rejection in both directions.
3. **Rising-edge detector** (`rtl/rise_detect.sv`, `tb/test_rise_detect.py`).
   *Purpose:* turn levels into events, and decide between a combinational and
   a registered output.
4. **Compose them** (`rtl/button_pipeline.sv`, `tb/test_button_pipeline.py`).
   *Purpose:* module hierarchy, and passing parameters down. The test also
   shows in numbers what happens without the debouncer (`bypass=1`).
5. **Synchronize the reset** (`board/m4_top.sv`).
   *Purpose:* notice that the reset button is an asynchronous input too.

## Check yourself

- In simulation your synchronizer has *exactly* 2 cycles of latency. On real
  hardware, can it ever be 3? Can the output ever be wrong, or only late?
- Why must nothing else in the design read the first flop of the
  synchronizer?
- Your debouncer uses `STABLE_CYCLES = 1_000_000` on the board. What's the
  slowest button-press rate it can still count reliably?

## On the board

```
make bit M=m4 && make program M=m4
```

- **BTNC** (centre button): each press adds 1 to the binary count on LED0–LED15.
- **SW0 = 1** bypasses the debouncer. Press the button a few times and watch
  the count sometimes jump by more than one. How often depends on your
  particular button.
- **CPU_RESET** clears the count.
