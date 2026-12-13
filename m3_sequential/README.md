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

1. **Register** (`rtl/reg_en.sv`). Implement it, and test hold, load and
   reset.
2. **Blocking vs nonblocking** (`rtl/shift3.sv`). Implement both versions,
   explain the difference you see in the waveform, then delete the blocking
   one.
3. **Counter** (`rtl/counter.sv`). Implement and test it.
4. **Clock-enable generator** (`rtl/strobe_gen.sv`). Implement it and test
   the exact tick timing at every DIV the test runs.
5. **1 Hz toggle** (`board/m3_top.sv`). Make LED1 toggle once per second.
6. **A calculator that remembers** (`board/m3_calc.sv`). In m2, the
   calculator's LEDs go dark when you let go of the button. Use your
   `reg_en` to hold the last result (`make test M=m3 T=m3_calc`), then try
   it on the board with `B=calc`. This reuses all of m2's calculator, so
   finish that first.
7. **A calculator that remembers the operation** (`board/m3_alt_calc.sv`).
   The other way round from task 6: press a button once to choose the
   operation, then flip the switches and watch the result change live
   (`make test M=m3 T=m3_alt_calc`, board: `B=alt_calc`). What does the
   register hold this time, and how wide is it?

## Running the testbench

```
make lint M=m3
make test M=m3                 # or T=reg_en, T=shift3, T=counter, T=strobe, T=m3_calc, T=m3_alt_calc
make waves M=m3 T=strobe_gen-DIV5
```

Clocked tests follow one timing rule: inputs are driven and outputs are read
at the falling edge (`mid_cycle` in `common/tb/tbhelpers.py`), so each
check is one rising edge after the stimulus. `setup_clocked(dut)` starts the
100 MHz clock and applies reset. The tests use small parameters (counter
WIDTH 4; strobe_gen DIV 1, 2, 5, 16) so interesting behaviour happens within
a few cycles.

## Check yourself

- In `always_ff`, `a <= b; b <= a;` swaps two registers. What does
  `a = b; b = a;` do, and why?
- Your 1 Hz LED and the "seconds" counter both change once per second.
  How many clocks does the design have?
- In `counter`, nothing is written for the "hold" case. Why is that safe in
  `always_ff` when it caused a latch in `always_comb`?
- True or false: in sequential blocks you should use blocking assignments,
  and in combinational blocks nonblocking ones. (From *The FPGA Programming
  Handbook*, chapter 4.)
- True or false: it's best to reset every flip-flop in a design. Which of
  your registers actually need a reset? (Same chapter.)
- In `m3_calc`, the buttons go straight from the pins into your register's
  enable. What could go wrong with that? (Module 4 is about exactly this.)

## On the board

```
make bit M=m3 B=top && make program M=m3 B=top
```

- **LED0** blinks (bit 26 of a free-running counter).
- **LED8–LED15** count seconds in binary.
- **LED1** toggles at 1 Hz once task 5 is done.
- **CPU_RESET** (the red button) restarts everything.

With `B=calc` (task 6): SW8–SW15 = A, SW0–SW7 = B, and the five buttons
choose the operation as in m2's `B=calc`. The result stays on the LEDs after
you let go; CPU_RESET clears it.

With `B=alt_calc` (task 7): the same switches and buttons, but a button press
chooses the operation and the LEDs then follow the switches until you press
another one. CPU_RESET forgets the operation.

After `make bit`, `timing_summary.rpt` now reports a WNS (worst negative
slack) for the 100 MHz clock.
