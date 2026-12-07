# Module 1: SystemVerilog basics and gates

## Why

An FPGA doesn't run your code; it *becomes* your circuit. A SystemVerilog
`module` describes a piece of hardware with inputs and outputs. Each `assign`
describes a wire that is permanently connected, and every line of logic runs at
the same time. If you're used to OCaml, a useful mental model is a pure
function from inputs to outputs that is evaluated continuously. Ordering
between statements doesn't exist the way it does in software.

This module covers the minimum syntax you need to describe that hardware:

- `module`, ports, and `logic`
- `assign`
- `always_comb`

It also covers the two ways to test it:

- a traditional SystemVerilog testbench, which is what most books and older
  code use
- cocotb, which is what the rest of this tutorial uses

## Read / Watch

- **Harris & Harris, *Digital Design and Computer Architecture, RISC-V
  Edition*, chapter 4 (Hardware Description Languages)**: the introduction and
  the combinational-logic sections, i.e. bitwise operators, `assign`, and
  `always_comb`. Read only the SystemVerilog examples; skip the VHDL ones. Read
  the testbench section at the end of the chapter before task 5.
- **HDLBits**, which are short in-browser exercises and well worth doing:
  [Step_one](https://hdlbits.01xz.net/wiki/Step_one),
  [Wire](https://hdlbits.01xz.net/wiki/Wire),
  [Notgate](https://hdlbits.01xz.net/wiki/Notgate),
  [Andgate](https://hdlbits.01xz.net/wiki/Andgate),
  [Norgate](https://hdlbits.01xz.net/wiki/Norgate),
  [Xnorgate](https://hdlbits.01xz.net/wiki/Xnorgate),
  [Wire_decl](https://hdlbits.01xz.net/wiki/Wire_decl),
  [7458](https://hdlbits.01xz.net/wiki/7458). For testbenches:
  [Tb/tb1](https://hdlbits.01xz.net/wiki/Tb/tb1).
- ***The FPGA Programming Handbook* (2nd ed.)**: chapter 2 (languages and the
  Vivado flow) and the start of chapter 3. Its plain testbench is
  [CH3/SystemVerilog/tb/tb.sv](https://github.com/PacktPublishing/The-FPGA-Programming-Handbook-Second-Edition/blob/main/CH3/SystemVerilog/tb/tb.sv).
  The book's repo contains **complete solutions**; look at them after you've
  attempted a task, not before.
- **Nexys A7 reference manual**, the *Basic I/O* section, which covers how the
  switches and LEDs are wired:
  <https://digilent.com/reference/programmable-logic/nexys-a7/reference-manual>

## Tasks

1. **Switches to LEDs** (`rtl/sw_led.sv`). Implement it, and write a test
   that would catch any wiring mistake.
2. **Gates with `assign`** (`rtl/gates.sv`). Implement the six gates, and
   check every output for every input combination.
3. **Gates with `always_comb`** (`rtl/gates_comb.sv`). Implement the same
   behaviour procedurally. The task 2 test runs against both versions.
4. **Majority vote** (`rtl/majority.sv`). Implement it from its truth table,
   and test it exhaustively against a Python reference model.
5. **A traditional testbench** (`tb/tb_gates.sv`). Extend it to cover every
   input combination, and make it self-checking.
6. **Read your waveforms.** For each test, predict the waveform first (see
   the prompt at the top of each test file), then compare it with
   `make waves`.

## Running the testbench

```
make lint M=m1                 # every rtl/ file and the board top, -Wall
make test M=m1                 # all cocotb tests (T=gates, T=majority, ... to filter)
make waves M=m1 T=gates        # newest waveform for that test
make svtb M=m1                 # the plain SystemVerilog testbench (task 5)
make waves M=m1 T=svtb
make xsim M=m1                 # the same testbench in Vivado's simulator
make xsim M=m1 GUI=1           # ... in Vivado's waveform viewer (needs the PC's screen)
```

Every test starts out failing. A smoke check fails until your RTL is
right, and each `todo("...")` call fails with `TODO(tb): ...` until you
replace it with your own checks. Shared helpers (`settle`, `as_int`,
`run_sim`, ...) are documented in `common/tb/tbhelpers.py`.

## Check yourself

- `assign y = a & b;` and an `always_comb` block containing `y = a & b;`
  produce the same hardware. What does *the order of two `assign`
  statements* mean in a module, and what does the order of two lines inside an
  `always_comb` block mean?
- In the plain testbench, why does the testbench need `#10` between applying
  inputs and printing outputs? What would print without it?
- What is the difference between `!=` and `!==` when one side is `x`?

## On the board

```
make bit M=m1 && make program M=m1
```

| Input | Output |
|---|---|
| SW0–SW7 | LED0–LED7 (task 1) |
| SW8 = a, SW9 = b | LED8–LED13 = and, or, xor, nand, nor, not a (task 2) |
| SW10–SW12 | LED14 = majority (task 4) |

The board top `board/m1_top.sv` instantiates `gates`. To try `gates_comb`
on hardware, swap it in (and update `BOARD_SRCS` in `module.mk`).
