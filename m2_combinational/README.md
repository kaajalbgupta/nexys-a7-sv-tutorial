# Module 2: Combinational building blocks

## Why

Almost every digital design is built from a handful of combinational parts:

- bit slicing and concatenation, which are free because they're just wiring
- multiplexers, which choose between values
- adders
- decoders

Each of these is a pure function of the current inputs. Here you'll write
each one once, carefully, and test it thoroughly. Later modules reuse them,
and module 6 drives the 8-digit display with the 7-segment decoder you write
here.

You'll also meet the most common beginner bug in HDL: the **inferred latch**.
In `always_comb`, if some path through the block doesn't assign an output, the
hardware has to *remember* the old value. Remembering needs a storage element,
so the tools create a latch you didn't ask for. A latch makes timing analysis
unreliable, and it makes simulation and hardware disagree. Task 5 has you
create one on purpose so you recognise the warnings.

Widths matter more than they do in software. SystemVerilog silently extends
or truncates values to fit the destination. `make lint` (`-Wall`) flags width
mismatches; treat those warnings as bugs.

## Read / Watch

- **Harris & Harris, chapter 4**: the sections on combinational logic
  (operators, conditional assignment, bit swizzling), on `always_comb` with
  `case` and `if`, the "blocking and nonblocking assignments" guidelines (the
  combinational half), and parameterized modules.
- **HDLBits**:
  - vectors: [Vector0](https://hdlbits.01xz.net/wiki/Vector0),
    [Vector1](https://hdlbits.01xz.net/wiki/Vector1),
    [Vector2](https://hdlbits.01xz.net/wiki/Vector2),
    [Vectorgates](https://hdlbits.01xz.net/wiki/Vectorgates),
    [Vector3](https://hdlbits.01xz.net/wiki/Vector3),
    [Vectorr](https://hdlbits.01xz.net/wiki/Vectorr),
    [Vector4](https://hdlbits.01xz.net/wiki/Vector4),
    [Vector5](https://hdlbits.01xz.net/wiki/Vector5)
  - muxes: [Mux2to1v](https://hdlbits.01xz.net/wiki/Mux2to1v),
    [Mux9to1v](https://hdlbits.01xz.net/wiki/Mux9to1v),
    [Mux256to1v](https://hdlbits.01xz.net/wiki/Mux256to1v)
  - adders: [Hadd](https://hdlbits.01xz.net/wiki/Hadd),
    [Fadd](https://hdlbits.01xz.net/wiki/Fadd),
    [Adder3](https://hdlbits.01xz.net/wiki/Adder3),
    [Module_fadd](https://hdlbits.01xz.net/wiki/Module_fadd)
  - latches: [Always_if2](https://hdlbits.01xz.net/wiki/Always_if2),
    [Always_case](https://hdlbits.01xz.net/wiki/Always_case),
    [Always_nolatches](https://hdlbits.01xz.net/wiki/Always_nolatches)
- ***The FPGA Programming Handbook* (2nd ed.)**, chapter 3 (Combinational
  Logic). See
  [CH3/SystemVerilog/hdl/add_sub.sv](https://github.com/PacktPublishing/The-FPGA-Programming-Handbook-Second-Edition/blob/main/CH3/SystemVerilog/hdl/add_sub.sv)
  and `num_ones.sv` (complete solutions; read them afterwards).
- **Verilator warnings reference**: look up `WIDTH*` and `LATCH`:
  <https://verilator.org/guide/latest/warnings.html>
- **Nexys A7 reference manual**, *Seven-Segment Display* section (which
  explains why the segments are active-low):
  <https://digilent.com/reference/programmable-logic/nexys-a7/reference-manual>

## Tasks

1. **Bit tricks** (`rtl/bit_tricks.sv`). Implement every output and test all
   256 inputs against a Python model.
2. **Multiplexers** (`rtl/mux2.sv`, `rtl/mux4.sv`). Implement both, and test
   them at both widths.
3. **Parameterized adder** (`rtl/adder.sv`). Implement it two ways:
   behaviourally (`+`) and structurally (chained full adders). Test it at
   every width, and compare the two versions' utilization after `make bit`.
4. **7-segment decoder** (`rtl/seven_seg_decoder.sv`). Implement it, and
   fill in `SEG_N` in `tb/seg_table.py`. Module 6 reuses both.
5. **Latches** (`rtl/prio_enc.sv`). Implement and test the priority encoder.
   Then break it so it infers a latch, and observe what `make lint` and a
   Vivado build report. Do the Vivado build by temporarily instantiating it in
   `board/m2_top.sv` and adding it to `BOARD_SRCS` in `module.mk`. Then fix
   it again.
6. **Build it.** Run `make bit M=m2` and read the utilization and timing
   reports.

## Running the testbench

```
make lint M=m2
make test M=m2                 # or T=adder, T=mux, T=seven, T=prio, T=bit_tricks
make waves M=m2 T=adder        # add e.g. T=WIDTH16 to pick one parameter set
.venv/bin/python m2_combinational/tb/seg_table.py   # draws your SEG_N table
```

The mux and adder tests run once per parameter set (WIDTH 1/8 and 4/8/16).
Each set gets its own build directory and waveform. Failures in the 7-segment
test are drawn as ASCII digits in the log.

## Check yourself

- `logic [7:0] a; logic [3:0] b; assign b = a;` What does `b` get, and what
  does Verilator say about it?
- Why can a missing `else` in `always_comb` create a storage element, when
  nothing in the code says "remember"?
- Your adder test passed 500 random vectors. Name an input pair that random
  testing at WIDTH=16 is unlikely to hit, and that you'd want to test anyway.

## On the board

```
make bit M=m2 && make program M=m2
```

| Input | Output |
|---|---|
| SW0–SW7 = a, SW8–SW15 = b, BTNC = carry in | LED0–LED7 = sum, LED8 = carry out |

Try 0xFF + 0x01 and then hold BTNC. Do the LEDs match your test's model?
