# Module 6: The 8-digit 7-segment display

## Why

The display has 8 digits × 8 segments = 64 LEDs, but only 16 pins: 8 shared
segment lines (CA–CG, DP) and 8 anode enables (AN0–AN7). You show eight
different digits by **time-multiplexing**: light one digit at a time with its
pattern, and move to the next one about every millisecond. Persistence of
vision does the rest. This is the first design built mostly by *composing
modules you already wrote*. Good hierarchy is the point: small modules, each
tested separately, then wired together.

Task 2 adds a classic hardware algorithm, binary-to-BCD conversion, so the
display can show decimal numbers without a divider.

## Read / Watch

- **Nexys A7 reference manual**, the *Seven-Segment Display* section. It has
  the timing diagram for multiplexing, the refresh-rate recommendation, and
  explains why both anodes and cathodes are active-low:
  <https://digilent.com/reference/programmable-logic/nexys-a7/reference-manual>
- **Harris & Harris, chapter 4**: the section on structural modeling
  (building modules from other modules) and on parameterized modules.
- **HDLBits**:
  [Module](https://hdlbits.01xz.net/wiki/Module),
  [Module_pos](https://hdlbits.01xz.net/wiki/Module_pos),
  [Module_name](https://hdlbits.01xz.net/wiki/Module_name) for instantiation
  syntax, and
  [Mux256to1v](https://hdlbits.01xz.net/wiki/Mux256to1v).
- ***The FPGA Programming Handbook* (2nd ed.)**, chapter 4:
  [seven_segment.sv](https://github.com/PacktPublishing/The-FPGA-Programming-Handbook-Second-Edition/blob/main/CH4/SystemVerilog/counting_buttons/hdl/seven_segment.sv)
  and `cathode_top.sv` (complete solutions; read them afterwards).
- **Binary to BCD**: look up the "double dabble" algorithm.

## Tasks

1. **Display driver** (`rtl/sevenseg_mux.sv`): build it from your earlier
   modules, and test everything in its spec.
2. **Binary to BCD** (`rtl/bin2bcd.sv`): implement and test it, then find
   its cost in the utilization report.
3. **The calculator on the display** (`board/m6_calc.sv`): module 5's
   calculator, now showing all 32 bits in hex. It's wired up; write the
   logic that blanks leading zeros (spec in the header), then run
   `make test M=m6 T=m6_calc` and try it with `B=calc`. This is *The FPGA
   Programming Handbook*'s chapter 4 challenge.
4. **Stretch:** show the result in decimal instead. Your `bin2bcd` only
   takes 16 bits; what would a 32-bit version cost, and does it meet
   timing at 100 MHz? (The book's chapter 5 build failed timing on exactly
   this.)

## Running the testbench

```
make lint M=m6
make test M=m6                 # or T=mux, T=bcd, T=m6_calc
make waves M=m6 T=mux
```

The display test runs with `REFRESH_DIV = 4`. `scan(dut, cycles)` samples
the outputs every cycle and returns:

- what each digit showed while lit
- how many cycles had more than one anode active
- how many cycles had no anode active

`shown()` decodes the display into text using **your module-2 `SEG_N`
table**, so finish that first. The test compiles your m2 decoder and m3
`strobe_gen` along with your driver.

## Check yourself

- At `REFRESH_DIV = 100_000`, how often is each digit refreshed? What do you
  expect to see at `REFRESH_DIV = 100_000_000`? (Try it on the board.)
- What is ghosting, and how does your design avoid it?
- How does your binary-to-BCD design work, and how does its cost grow with
  the input width?

## On the board

```
make bit M=m6 B=top && make program M=m6 B=top
```

| SW15 | Display |
|---|---|
| 0 | SW0–SW14 in hex on the right four digits; a seconds counter in hex on the left four |
| 1 | SW0–SW14 in decimal |

This top reuses m2's decoder and m3's `strobe_gen` and `counter`.

**The calculator** (`B=calc`, task 3): the same buttons as m5's calculator
(BTNL +, BTNR −, BTNU ×, BTND ÷, BTNC =, CPU_RESET clears), with the result
on the display and the switches mirrored on the LEDs. It reuses your m4
button pipeline and m5 calculator.
