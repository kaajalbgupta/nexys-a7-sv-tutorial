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

1. **Traffic light** (`rtl/traffic_light.sv`): implement the Moore part as
   an enum-based state machine, and test the full sequence.
2. **Walk** (same file): add the Mealy `walk` output, and test that it
   reacts to `ped` without waiting for a clock edge.
3. **PWM** (`rtl/pwm.sv`): implement and test it.
4. **Stretch:** make the pedestrian request a latched, Moore-style feature
   with its own state, and update the tests.

## Running the testbench

```
make lint M=m5
make test M=m5                 # or T=traffic, T=pwm
make waves M=m5 T=traffic
```

The traffic-light test uses GREEN=3, YELLOW=1, ALL_RED=1 ticks.
`tick_driver` pulses `tick` every 4 clock cycles, `lights(dut)` returns the
two lights as letters (e.g. `"GR"`), and `record(dut, n)` samples them once
per tick for n ticks. The PWM test uses WIDTH=4.

## Check yourself

- How many states does your FSM have? Could it have fewer and still meet
  the spec?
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
