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
3. **Parameterized adder** (`rtl/full_adder.sv`, `rtl/adder.sv`). First write
   the one-bit full adder in `full_adder.sv` with gate operators; its carry-out
   is m1's majority function. Then implement `adder.sv` two ways:
   behaviourally (`+`) and structurally (a chain of WIDTH `full_adder`
   instances). Test it at every width, and compare the two versions'
   utilization after `make bit`.
4. **7-segment decoder** (`rtl/seven_seg_decoder.sv`). Make `hex` a 3-bit
   input and decode the digits 0–7. Fill in `SEG_N` in `tb/seg_table.py` for
   the same digits. Module 6 reuses both, and needs 0–F: you'll widen the
   input to 4 bits and add 8–F then.
5. **Latches** (`rtl/prio_enc.sv`). Implement and test the priority encoder.
   Then break it so it infers a latch, and observe what `make lint` and a
   Vivado build report (`make bit M=m2 B=prio`; the build summary counts
   latches). Then fix it again.

Tasks 6–9 follow *The FPGA Programming Handbook*'s chapter 3 project: a
five-function calculator. Read the chapter after you've written each piece,
since its code is complete solutions.

6. **Leading-one detector** (`rtl/leading_one.sv`). Write all four versions
   that `SELECTOR` chooses between: `priority case`, `unique case`, a loop
   that counts down with `break`, and a loop that counts up without one.
   Then build `B=lod` once per version (change `SELECTOR` in
   `board/m2_lod.sv`) and record the LUT count from each build summary. On
   the board, turn on several switches with the `UNIQUE_CASE` build. What
   happens, and why didn't the test catch it?
7. **Counting ones** (`rtl/num_ones.sv`). A for loop that works for any WIDTH.
8. **Signed add/subtract and multiply** (`rtl/add_sub.sv`, `rtl/mult.sv`).
   `add_sub` is two's complement, with `SELECTOR` choosing add or subtract
   through generate-if; `mult` is unsigned. Compare the multiplier's LUT
   count with the adder's.
9. **The calculator** (`board/m2_calc.sv`). The five units are already wired
   up; write the logic that lets the buttons choose which result the LEDs
   show (`make test M=m2 T=calc`). Then break it on purpose: change
   `always_comb` to `always_latch` and remove your default assignment. Build
   it and try it on the board. How do the LEDs behave, and how does the
   build summary explain it? Put it back.
10. **Build it.** Build and program each board top (see *On the board*), and
    read the utilization and timing reports in `build/m2_combinational/vivado/<top>/`.
11. **Stretch.** `add_sub` takes `a` and `b` as two separate ports. Make a
    custom type that holds both and use it instead (the book's chapter 3
    challenge). Should it be a `struct` or a `union`, and why?

## Running the testbench

```
make lint M=m2
make test M=m2                 # or T=full_adder, T=adder, T=mux, T=seven, T=prio, T=bit_tricks,
                               #    T=leading_one, T=num_ones, T=add_sub, T=mult, T=calc
make waves M=m2 T=adder        # add e.g. T=WIDTH16 to pick one parameter set
.venv/bin/python m2_combinational/tb/seg_table.py   # draws your SEG_N table
```

The mux and adder tests run once per parameter set (WIDTH 1/8 and 4/8/16).
`leading_one` and `add_sub` also run once per `SELECTOR`; pick one with e.g.
`T="leading_one and UP_FOR"`.
Each set gets its own build directory and waveform. Failures in the 7-segment
test are drawn as ASCII digits in the log.

## Check yourself

- `logic [7:0] a; logic [3:0] b; assign b = a;` What does `b` get, and what
  does Verilator say about it?
- Why can a missing `else` in `always_comb` create a storage element, when
  nothing in the code says "remember"?
- Your adder test passed 500 random vectors. Name an input pair that random
  testing at WIDTH=16 is unlikely to hit, and that you'd want to test anyway.
- How many bits do you need for the sum of two unsigned 8-bit numbers? Two
  signed ones? Their product?
- When is `break` in a for loop synthesizable? (Hint: could you rewrite the
  loop so it doesn't need one?)
- `unique case` and `priority case` both describe the same lookup. What does
  each one promise, who checks the promise, and what happens on the board
  when it's broken?

## On the board

Each design has its own board top and bitstream. Pick one with `B=`:

```
make bit M=m2 B=adder && make program M=m2 B=adder
```

| B= | Inputs | Outputs |
|---|---|---|
| `adder` | SW0–SW7 = a, SW8–SW15 = b, BTNC = carry in | LED0–LED7 = sum, LED8 = carry out |
| `mux` | four 4-bit inputs: SW0–3, SW4–7, SW8–11, SW12–15 | LED0–3 = mux2 (BTNC selects SW4–7); LED12–15 = mux4 (sel = {BTNL, BTNR}) |
| `bits` | SW0–SW7 = a; SW14–SW15 choose the view | LEDs: 00 zext, 01 sext, 10 doubled, 11 {nib_swap, reversed}; rightmost decimal point = parity |
| `seg` | SW0–SW2 = digit 0–7; SW8–SW15 turn display digits 0–7 on | the digit, on every digit that's on |
| `prio` | SW0–SW3 = req | LED0–LED1 = idx, LED2 = valid |
| `lod` | SW0–SW15 | LED0–LED4 = leading-one position (SW0 → 1, SW15 → 16, none → 0) |
| `calc` | SW8–SW15 = A, SW0–SW7 = B; hold a button | BTNC A×B, BTNU leading one, BTND count of ones, BTNL A+B, BTNR A−B (signed); none = off |

On `seg`, every lit digit shows the same thing: the digits share their
segment lines, so different values per digit needs module 6's multiplexing.

For the adder: try 0xFF + 0x01 and then hold BTNC. Do the LEDs match your test's model?
