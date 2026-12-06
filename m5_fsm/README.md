# Module 5: Finite state machines

## Why

A **state machine** is a register holding "where am I" plus combinational
logic that decides "where next" and "what to output". Every controller in the
rest of this tutorial is one: the UART transmitter and receiver, the VGA
square's motion, and the SPI accelerometer sequence. In OCaml terms, the state
is a variant type, next-state logic is a `match` on (state, inputs), and the
output logic is another `match`.

SystemVerilog has the variant type too: `typedef enum`. With an enum, Surfer
shows state names instead of numbers, and lint can catch a `case` that's
missing a state.

There are two kinds of outputs:

- **Moore** outputs depend only on the state. They change only at clock edges,
  so they're clean and easy to reason about.
- **Mealy** outputs depend on the state *and* the current inputs. They react
  within the same cycle, but they also pass input glitches straight through.

You'll build one of each and see the difference in the waveform.

## Read / Watch

- **Harris & Harris**:
  - chapter 3, the finite-state-machine section (state encodings, Moore vs
    Mealy, factoring)
  - chapter 4, the FSM section (the SystemVerilog idioms: state register,
    next-state `always_comb`, output logic)
- **HDLBits**:
  [Fsm1](https://hdlbits.01xz.net/wiki/Fsm1),
  [Fsm1s](https://hdlbits.01xz.net/wiki/Fsm1s),
  [Fsm2](https://hdlbits.01xz.net/wiki/Fsm2),
  [Fsm3comb](https://hdlbits.01xz.net/wiki/Fsm3comb),
  [Fsm3](https://hdlbits.01xz.net/wiki/Fsm3),
  [Fsm3s](https://hdlbits.01xz.net/wiki/Fsm3s), then
  [Lemmings1](https://hdlbits.01xz.net/wiki/Lemmings1) for fun, and
  [Exams/ece241_2013_q4](https://hdlbits.01xz.net/wiki/Exams/ece241_2013_q4).
- **ZipCPU**: lesson 3 of the
  [beginner's tutorial](https://zipcpu.com/tutorial/), "Finite state
  machines".
- ***The FPGA Programming Handbook* (2nd ed.)**, chapter 5. It has a
  [traffic_light.sv](https://github.com/PacktPublishing/The-FPGA-Programming-Handbook-Second-Edition/blob/main/CH5/SystemVerilog/hdl/traffic_light.sv)
  and Moore/Mealy versions of a calculator (`calculator_moore.sv`,
  `calculator_mealy.sv`). These are complete solutions to a very similar
  problem, so **finish yours first**, then compare.
- **Nexys A7 reference manual**, the *Basic I/O* section on the tri-color
  LEDs, which explains why they need dimming:
  <https://digilent.com/reference/programmable-logic/nexys-a7/reference-manual>

## Tasks

1. **Moore traffic light** (`rtl/traffic_light.sv`, `tb/test_traffic_light.py`).
   *Purpose:* write the three-part FSM idiom (state register, next state,
   outputs) with an enum and a timer. Before coding, draw the state diagram
   on paper: bubbles, arrows, and the condition on each arrow.
2. **A Mealy output** (`walk`).
   *Purpose:* feel the difference between Moore and Mealy outputs. The test
   checks that `walk` responds to `ped` *without* waiting for a clock edge.
3. **PWM dimmer** (`rtl/pwm.sv`, `tb/test_pwm.py`).
   *Purpose:* a counter plus a comparator, which is the simplest "analog"
   output. On the board, the RGB LEDs at full brightness are unpleasant.
4. **Stretch: make the pedestrian request Moore.** Latch a press of the
   button into a "request" register. When a request is pending, extend the
   next all-red phase with a `WALK` state of its own, where `walk` is a Moore
   output. Extend the tests to match. Which version would you rather put in a
   real crossing, and why?

## Check yourself

- Why does the FSM need two separate "both red" states, when the outputs are
  identical in both?
- If `ped` glitched for 1 ns in the middle of a cycle, which output could
  show the glitch, `walk` or `ns_rgb`? Why?
- What would Vivado infer if your output `case` forgot one state and had no
  default? (Module 2.)

## On the board

```
make bit M=m5 && make program M=m5
```

| Input / output | Function |
|---|---|
| LED16, LED17 | north-south and east-west lights. The sequence is green 5 s, yellow 2 s, all-red 1 s. |
| SW0–SW7 | brightness; start low, e.g. only SW4 on |
| BTNC (hold) | pedestrian button; LED0 shows `walk` |

This board top reuses `strobe_gen` from module 3 and `button_pipeline` from
module 4, so both need to be finished. If the lights misbehave, `make test` in
m3 and m4 first.
