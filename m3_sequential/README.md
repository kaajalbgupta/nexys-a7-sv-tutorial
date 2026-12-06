# Module 3: Sequential logic

## Why

Combinational logic has no memory. To count, wait, or remember anything, you
need **flip-flops**. A flip-flop samples its input on a clock edge and holds
the value until the next edge. Every synchronous design follows the same
pattern: the state lives in registers, and all registers update together on
the rising edge. Between edges, combinational logic computes the next state
from the current state and the inputs. In OCaml terms, it's
`state' = f(state, inputs)`, applied once per clock tick.

SystemVerilog has a dedicated block for this, `always_ff @(posedge clk)`, and
a dedicated assignment for it, nonblocking `<=`. A nonblocking assignment
means "compute every right-hand side using the values from before the edge,
then update all the registers at once." Task 2 shows what goes wrong if you
use `=` instead.

You'll also learn the FPGA way to make things slow. The board's clock is
100 MHz, and you want something that happens at 1 Hz. **Don't** make a new
1 Hz clock out of a counter bit. Clocks on an FPGA run on dedicated routing
networks, and a home-made clock bypasses them: it creates a second clock
domain with unknown skew, and timing analysis can't reason about it properly.
Instead, keep one clock and generate a **clock enable**, which is a one-cycle
pulse every N cycles that tells logic "act now".

## Read / Watch

- **Harris & Harris, chapter 4**: the sequential-logic sections on registers,
  resettable and enabled registers, and the guidelines for blocking vs
  nonblocking assignment. Chapter 3's sections on latches and flip-flops and
  on synchronous logic design give the circuit-level picture.
- **HDLBits**:
  - flip-flops: [Dff](https://hdlbits.01xz.net/wiki/Dff),
    [Dff8](https://hdlbits.01xz.net/wiki/Dff8),
    [Dff8r](https://hdlbits.01xz.net/wiki/Dff8r)
  - counters: [Count15](https://hdlbits.01xz.net/wiki/Count15),
    [Count1to10](https://hdlbits.01xz.net/wiki/Count1to10),
    [Countslow](https://hdlbits.01xz.net/wiki/Countslow) (a count enable)
- **ZipCPU**:
  - [Rules for new FPGA designers](https://zipcpu.com/blog/2017/08/21/rules-for-newbies.html),
    especially the rule about a single clock
  - [Controlling Timing within an FPGA](https://zipcpu.com/blog/2017/06/02/generating-timing.html),
    which covers clock enables and fractional dividers
  - Lesson 2 of the [beginner's tutorial](https://zipcpu.com/tutorial/),
    "Registers and blinky"
- ***The FPGA Programming Handbook* (2nd ed.)**, chapter 4: the `simple_ff`
  and `blocking` examples in
  [CH4/SystemVerilog](https://github.com/PacktPublishing/The-FPGA-Programming-Handbook-Second-Edition/tree/main/CH4/SystemVerilog)
  (complete solutions).
- **Project F**:
  [Hello Nexys, Part 1](https://projectf.io/posts/hello-nexys-1/) (blinky on
  this exact board).

## Tasks

The testbench timing rule is in `common/tb/tbhelpers.py` under `mid_cycle`:
tests drive inputs and read outputs at the *falling* edge, so each check is
one rising edge after the input changed.

1. **Register with reset and enable** (`rtl/reg_en.sv`, `tb/test_reg_en.py`).
   *Purpose:* write the `always_ff` template that you'll use for every
   register from here on.
2. **Blocking vs nonblocking** (`rtl/shift3.sv`, `tb/test_shift3.py`).
   *Purpose:* see in a waveform why registers use `<=`. Predict, run,
   explain, then delete the blocking version.
3. **Counter** (`rtl/counter.sv`, `tb/test_counter.py`).
   *Purpose:* state plus next-state logic, and a Python model checked every
   cycle.
4. **Clock-enable generator** (`rtl/strobe_gen.sv`, `tb/test_strobe_gen.py`).
   *Purpose:* the right way to slow things down. It's tested at DIV = 1, 2, 5,
   and 16. The edge cases (DIV=1) are where the bugs hide.
5. **1 Hz toggle** (`board/m3_top.sv`).
   *Purpose:* use a clock enable in practice. The board top's LED1 has a TODO.

## Check yourself

- In `always_ff`, `a <= b; b <= a;` swaps two registers. What does
  `a = b; b = a;` do, and why?
- Your 1 Hz LED and the "seconds" counter both change once per second.
  How many clocks does the design have?
- In `counter`, nothing is written for the "hold" case. Why is that safe in
  `always_ff` when it caused a latch in `always_comb`?

## On the board

```
make bit M=m3 && make program M=m3
```

- **LED0** blinks (bit 26 of a 100 MHz counter). Work out how often it should
  toggle before you look.
- **LED8–LED15** count seconds in binary.
- **LED1** toggles at 1 Hz once task 5 is done.
- **CPU_RESET** (the red button) restarts everything.

After `make bit`, open `timing_summary.rpt`. Now that there's a clock, there's
a WNS (worst negative slack). How much slack does a 27-bit counter have at
100 MHz?
