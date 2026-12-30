# Roadmap: folding *The FPGA Programming Handbook* into the modules

*The FPGA Programming Handbook*, 2nd ed. (Bruno & Eschemann, Packt) uses the
same board (Nexys A7) and the same language. This file maps each chapter onto
this tutorial's modules and lists what still has to be added. Page numbers are
the book's printed page numbers.

Ground rules for every addition:

- **You write the hardware.** Each addition is an RTL skeleton with a TODO and
  a placeholder. Its cocotb test, board top, constraints and Makefile wiring
  come finished.
- **Read the book's code afterwards.** Its repository is complete solutions.
- **One bitstream per design** (`make bit M=<module> B=<name>`), as in m2.

## Chapter → module map

| Chapter | Book project | Where | Status |
|---|---|---|---|
| 1–2 Architectures, tools | Project 1: switches to LEDs | m1 | covered |
| 3 Combinational logic | Project 2: LOD, ones count, add/sub, multiplier, calculator | m2 tasks 6–9 | **added** |
| 4 Counting button presses | Project 3: 7-segment counter, debouncing, ILA, CDC; challenge: calculator on the display | m3, m4, m6 | **added**: m3 tasks 6–7, m4 task 6 (ILA), m4 task 7 (multi-bit CDC, with an MMCM) and questions, m6 task 3 |
| 5 Let's build a calculator | Project 4: FSM calculator with divider; Project 5: traffic light, PWM | m5 | **added**: m5 tasks 5–9; the MMCM went into m4 task 7 instead |
| 6 FPGA resources | Projects 6–7: PDM microphone, BRAM, FIFO, temperature sensor (I2C) | m10 | RAM, ROM, register file and FIFO **added**; microphone and I2C temperature sensor not started |
| 7 Math, parallelism, pipelining | Projects 8–9: fixed point, floating point, pipelining | new module | not started |
| 8 AXI | Project 10: AXI streaming IP, IP Integrator | — | optional (Vivado GUI flow) |
| 9 MIG and DDR2 | Project 11: external memory | — | skipped (IP generator flow) |
| 10 VGA | Project 12: VGA with registers and text | m8 | timing, bars and square covered; text mode to add |
| 11 Bringing it together | Projects 13–14: PS/2 keyboard, everything on VGA | new module | not started |
| 12 PMODs: SPI and UART | UART (16550 registers), SPI accelerometer | m7, m9 | covered; register interface optional |
| 13 MicroBlaze | soft CPU | — | skipped (Vitis flow); a RISC-V CPU repo comes after this tutorial |
| 14 Advanced topics | interfaces, structs, assertions, pipelining for timing | spread out | see below |

## Additions per module

### m3 / m4: sequential logic, real-world inputs (ch. 4, pp. 105–147)

Done: m3 task 6 (the m2 calculator holds its result in `reg_en`), the
chapter's questions in m3's and m4's "Check yourself", and the chapter's
challenge as m6 task 3 (the calculator on the display). Still to do:

- ~~**The ILA** (pp. 134–139)~~: done, as m4 task 6. A board source ending
  in `.tcl` is an IP script that `scripts/build.tcl` generates (see
  `m4_inputs/board/ila_m4.tcl`), and `make ila` opens the hardware manager
  on it; any later module can do the same. (`mark_debug` insertion needs a
  paid license; the ILA IP doesn't.)
- ~~**Passing data between clock domains** (pp. 140–145)~~: done, as m4
  task 7. `gray_cdc` and `handshake_cdc` carry a counter from 100 MHz to
  65 MHz; the tests run two unrelated clocks and check the crossing bus by
  name (one bit per change; steady around every capture). The board build
  (`B=cdc`) also writes `cdc.rpt` and `clock_interaction.rpt`.

### m5: state machines (ch. 5, pp. 149–190)

Done: tasks 5–9 (package, divider, calculator FSM, board, signed-numbers
stretch), with Clear on CPU_RESET so BTND can divide (the book's
question 4). The MMCM went into m4 task 7, where a second clock is needed.

- **The FSM calculator** (Project 4, pp. 161–174): m2's calculator rebuilt
  with registered operands and an operation entered over several button
  presses, shown on the 7-segment display. Uses m4's button pipeline.
- **Non-restoring divider** (pp. 174–183): a multi-cycle state machine, plus
  sizing the intermediate remainder. A good test target, since its exact
  cycle-by-cycle timing can be checked.
- **SystemVerilog packages** (pp. 161–165): move shared types, such as the
  calculator's op enum, into a package.
- ~~**An MMCM** (pp. 169–174)~~: done in m4 task 7
  (`m4_inputs/board/clk_wiz_m4.tcl`), since that's where two clocks are
  first needed.

### m10: memory, and later the on-board sensors (ch. 6, pp. 191–232)

Done: a RAM, a ROM loaded from a file, a RISC-V register file (not in the
book; it's for the CPU repo) and a synchronous FIFO, all inferred from RTL.
Still to do: `xpm_memory`, and the two sensor projects.

- **Block RAM**: ~~inferred from RTL~~ (done: m10 tasks 1–2), then
  `xpm_memory` (pp. 201–211). Verilator simulates the inferred version;
  `xpm_*` needs a simulation stub.
- ~~**A FIFO** (pp. 223–229)~~: done, as m10 task 4.
- **PDM microphone** (Project 6, pp. 192–218): capture audio into BRAM and
  play it back on the audio jack.
- **Temperature sensor over I2C** (Project 7, pp. 218–230): the ADT7420 on
  the board. A new protocol: m9 covers SPI, not I2C.

### New module: fixed point and pipelining (ch. 7, pp. 235–267)

- **Fixed-point arithmetic** (Project 8, pp. 238–250): convert the
  temperature reading to °C/°F in fixed point and show it on the 7-segment
  display.
- **Pipelining** (pp. 262–265, and ch. 14 pp. 494–500): pipeline a slow
  datapath, then read WNS in `timing_summary.rpt` before and after.
- **Floating point** (Project 9) is optional: the book uses Vivado's
  floating-point IP.

### m8: VGA (ch. 10, pp. 343–375)

- **Text mode** (pp. 360–371): a character ROM and text buffer in BRAM, so
  it comes after the memory module.
- **Register interface** (pp. 349–352): optional, since it's AXI-Lite in the
  book.

### New module: PS/2 keyboard (ch. 11, pp. 377–411)

- **Keyboard receiver** (Project 13): the Nexys A7's USB host chip presents
  a USB keyboard as PS/2.
- **Put it together** (Project 14): type onto the VGA text screen, and show
  the temperature and audio data from earlier.

### m7 / m9: UART and SPI (ch. 12, pp. 413–442)

Already covered. An optional stretch: give m7's UART the book's 16550-style
register interface (pp. 422–427).

### Ch. 14 language topics, spread out

| Topic | Where it fits |
|---|---|
| `interface` (p. 476) | m7 or m9: bundle the valid/ready or SPI signals |
| Structs (p. 480) | m2 stretch task 11 (done); m5 calculator state |
| Indexed part select `+:` / `-:` (p. 485) | m6 digit selection |
| Assertions (p. 490) | m7 handshake rules; m5 FSM invariants |
| Bit-width mismatches (p. 492) | m2 already, through `make lint` |
| Pipelining for timing (p. 494) | fixed-point module |
