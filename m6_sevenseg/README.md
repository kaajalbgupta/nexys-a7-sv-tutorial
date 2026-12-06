# Module 6: The 8-digit 7-segment display

## Why

The display has 8 digits × 8 segments = 64 LEDs, but only 16 pins: 8 shared
segment lines (CA–CG, DP) and 8 anode enables (AN0–AN7). You show eight
different digits by **time-multiplexing**: light one digit at a time with its
pattern, and move to the next one about every millisecond. Persistence of
vision does the rest. This is the first design built mostly by *composing
modules you already wrote*:

- your module-2 decoder
- your module-3 clock-enable generator
- a counter and a mux

Good hierarchy is the point: small modules, each tested separately, then
wired together.

Task 2 adds a classic hardware algorithm, binary-to-BCD ("double dabble"),
so the display can show decimal numbers. Software would just divide by 10;
hardware dividers are expensive, so here you shift and add instead.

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
  [Mux256to1v](https://hdlbits.01xz.net/wiki/Mux256to1v) for indexed
  part-selects like `value[idx*4 +: 4]`.
- ***The FPGA Programming Handbook* (2nd ed.)**, chapter 4:
  [seven_segment.sv](https://github.com/PacktPublishing/The-FPGA-Programming-Handbook-Second-Edition/blob/main/CH4/SystemVerilog/counting_buttons/hdl/seven_segment.sv)
  and `cathode_top.sv` (complete solutions; read them afterwards).
- **Double dabble**: write the algorithm out by hand for one number before
  coding. The description in `rtl/bin2bcd.sv` is enough.

## Tasks

1. **Multiplexed driver** (`rtl/sevenseg_mux.sv`, `tb/test_sevenseg_mux.py`).
   *Purpose:* module hierarchy and reuse, plus avoiding "ghosting". The test
   scans the outputs and decodes what a human would see. Decoding uses your
   module-2 `SEG_N` table, so finish that first. You write the checks:
   - the right characters
   - equal brightness for every digit
   - no ghosting
   - blanking and decimal points
2. **Binary to BCD** (`rtl/bin2bcd.sv`, `tb/test_bin2bcd.py`).
   *Purpose:* `for` loops in `always_comb` unroll into hardware. After
   `make bit M=m6`, find out from `utilization.rpt` how many LUTs it costs.
3. **Read the hierarchy.** In `build/m6_sevenseg/vivado/utilization.rpt`,
   scroll to the hierarchical section, or open `post_synth.dcp` in the Vivado
   GUI. Which of your modules uses the most LUTs?

## Check yourself

- At `REFRESH_DIV = 100_000`, how often is each digit refreshed? What do you
  expect to see at `REFRESH_DIV = 100_000_000`? (Try it on the board.)
- What is ghosting? Which ordering of registers and combinational logic
  causes it, and which ordering prevents it?
- Why does the double-dabble algorithm add 3 to digits that are ≥ 5 *before*
  the shift, rather than adding 6 to digits that are ≥ 10 after it?

## On the board

```
make bit M=m6 && make program M=m6
```

| SW15 | Display |
|---|---|
| 0 | SW0–SW14 in hex on the right four digits; a seconds counter in hex on the left four |
| 1 | SW0–SW14 in decimal |

This top reuses m2's decoder and m3's `strobe_gen` and `counter`.
