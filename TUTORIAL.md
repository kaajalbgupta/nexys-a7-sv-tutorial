# SystemVerilog on the Nexys A7: a hands-on tutorial

Ten modules take you from "a wire between a switch and an LED" to "tilt the
board and a square moves on a VGA monitor". Each module gives you:

- a README with the module's goal, what's new in it (and what to read), a
  numbered task list, and how to run its testbench. The task lists get
  vaguer as the modules go on: by module 10 you're given a spec and expected
  to work out the rest.
- RTL skeletons: the module's ports and a behavioural spec in the header,
  plus a placeholder block that drives constant outputs. They lint clean and
  compile, so the tests run and fail for a reason.
- cocotb testbenches with all the plumbing done. Each has smoke checks that
  fail until the RTL works, and `todo(...)` stubs where your own tests go.
- Numbered TODO comments. `TODO(task 3)` marks where your code for task 3 in
  that module's README goes. In modules 1–3 they also list what each test
  should check. From module 4 on they only mark the spot: the spec in the
  header is what you work from. `TODO(m4 task 5)` means task 5 of module 4.
- a board top and constraints for the Nexys A7-100T

There are **no solutions** in this repo. Some reading links point to complete
designs; the READMEs say when, and it's best to look at those *after* you've
made your own attempt. There are no hints either. If you're stuck and want
one, ask for it.

## Contents

- [Setup](#setup)
- [The workflow](#the-workflow)
- [Conventions](#conventions)
- [Working from the Mac](#working-from-the-mac)
- [Editor setup](#editor-setup)
- Modules: [1](#module-1-basics) · [2](#module-2-combinational-building-blocks) ·
  [3](#module-3-sequential-logic) · [4](#module-4-real-world-inputs) ·
  [5](#module-5-state-machines) · [6](#module-6-memories) ·
  [7](#module-7-7-segment-display) · [8](#module-8-uart) · [9](#module-9-vga) ·
  [10](#module-10-spi-accelerometer)
- [Reading list](#reading-list)

## Setup

Everything is a user-level install: no sudo, nothing outside `~/tools` and
this repo.

```
make setup     # installs missing tools, creates .venv, then runs `make doctor`
```

| Tool | Where | Notes |
|---|---|---|
| Verilator 5.055 (devel) | `~/tools/oss-cad-suite` | YosysHQ OSS CAD Suite nightly 2026-12-06. Also includes GTKWave, Yosys, Icarus. |
| Surfer 0.7.0 | `~/tools/bin/surfer` | Official Linux build. The copy inside OSS CAD Suite needs a newer glibc than Ubuntu 24.04 has. |
| lz4 headers | `~/tools/lz4` | Unpacked from Ubuntu's `liblz4-dev` .deb. Verilator's FST waveform writer needs them; the runtime library is already installed. |
| cocotb 2.1.0, pytest, pyserial, Pillow | `.venv/` | `requirements.txt` |
| Vivado 2026.2 | `~/tools/Xilinx/2026.2` | Sourced only inside `make bit` / `make program` |

The Makefile sets its own `PATH`, so you don't need to source anything.
On a Mac, `make setup` uses Homebrew instead; see
[Working from the Mac](#working-from-the-mac).

`make doctor` prints every tool version and checks that the board's UART is
visible.

## The workflow

Every task follows the same loop:

```
1. write RTL         edit mN_*/rtl/*.sv
2. lint              make lint M=mN          verilator --lint-only -Wall: fix every warning
3. test              make test M=mN [T=x]    cocotb + pytest; T filters by test name
4. read waveforms    make waves M=mN [T=x]   newest FST for that test, in Surfer
5. build             make bit M=mN           Vivado: synth, place, route, reports, bitstream
6. program           make program M=mN       JTAG, volatile (lost at power-off)
```

Before step 3, read the "predict the waveform" prompt at the top of the test
file and actually write down your prediction. Comparing it with the real
waveform in step 4 is where most of the learning happens.

What you get from each step:

- **`make test`** prints one line per cocotb test (PASS/FAIL plus the first
  line of the failure). It also gives paths to the full log and the waveform,
  under `build/<module>/sim/<test file>/<toplevel>[-<params>]/`. Tests that
  still contain `todo()` fail with `TODO(tb): …` so they can't pass by
  accident.
- **`make waves`** opens Surfer with the top-level signals already added.
  Expand the scope to see internal signals. `WAVE_VIEWER=gtkwave make waves …`
  uses GTKWave instead.
- **`make bit`** leaves its reports in `build/<module>/vivado/`:
  `timing_summary.rpt` (look at WNS), `utilization.rpt`,
  `utilization_synth.rpt`, `drc.rpt`, `methodology.rpt`, and `vivado.log`.
  The console ends with a summary of LUT, flip-flop and **latch** counts, and
  whether timing was met.
- **`make svtb M=m1`** runs module 1's plain SystemVerilog testbench.
- **`make term`** opens a 115200-baud terminal on the board's UART (module 8).
- **`make lint-all` / `make test-all`** run every module.
- **`make hw-detect`** lists JTAG devices (read-only).
- **`make ila M=m4 B=top`** programs the board and opens Vivado's hardware manager
  on the design's ILA (an IP core the board top instantiates; see
  `m4_inputs/board/ila_m4.tcl`). It needs the PC's desktop session.

**Vivado's simulator.** *The FPGA Programming Handbook* uses Vivado's
built-in simulator (xsim) through the Vivado GUI. Here, `make xsim M=m1` runs
the plain SystemVerilog testbench in xsim, and `GUI=1` opens it in Vivado's
waveform viewer. cocotb doesn't support xsim, so the cocotb tests run in
Verilator only; for those, use `make waves`. xsim needs the PC's own display;
from the Mac, use Surfer (`make remote-waves`).

## Conventions

- **Clock and reset.** There is one clock, `clk`, at 100 MHz. `rst` is an
  active-high *synchronous* reset. Board tops make it from the active-low
  `CPU_RESETN` button; module 4 fixes the remaining metastability risk.
- **Active-low signals end in `_n`** (`seg_n`, `an_n`). Board pins keep
  Digilent's names from the master XDC.
- **Placeholder tie-offs.** Skeletons tie unused inputs into a signal called
  `unused_inputs`, because Verilator doesn't warn about signals whose names
  start with `unused`. Delete the placeholder block once you use the inputs.
- **Testbench timing rule** (see `common/tb/tbhelpers.py`). Clocked tests
  drive inputs and read outputs at the **falling edge** (`mid_cycle`), so
  every check is exactly one rising edge after the stimulus. Combinational
  tests drive inputs and then call `settle()`.
- **Constraints** are generated from Digilent's unmodified master file,
  `constraints/Nexys-A7-100T-Master.xdc`, with `scripts/xdc_pick.py`. So
  every pin number is Digilent's. If you add a port:
  ```
  python3 scripts/xdc_pick.py mN_x/board/mN_top.xdc CLK100MHZ SW LED ...
  ```
- **Reuse.** Later modules use your earlier RTL directly (see each
  `module.mk`). A bug in module 3's `counter` shows up again in module 4's
  board build, so fix it at the source.
- **Watch out for `// verilator` in comments.** Verilator reads any comment
  starting with `// verilator` (or `/* verilator`) as a directive, so don't
  start a comment with that word.

## Working from the Mac

Linting, tests and waveforms run on the Mac itself (Apple silicon, with
[Homebrew](https://brew.sh) in `/opt/homebrew`). Clone the repo and use the same commands:

```
make setup                 # Homebrew: verilator, surfer, lz4, uv; then the Python venv
make lint  M=m5
make test  M=m5 T=traffic
make waves M=m5 T=traffic
```

`make setup` turns `build` and `.venv` into links to folders outside the repo
(`~/.cache/nexys-a7-sv-tutorial` and `~/.venvs/nexys-a7-sv-tutorial`), so the
repo can live in Google Drive or iCloud without syncing generated files.

Vivado doesn't run on macOS, so `make bit`, `program`, `ila`, `xsim` and `hw-detect`
need the PC. Move your work between the two with git (commit, push, pull). To
build or program from the Mac without committing, use the PC over ssh:

```
make remote M=m3                  # rsync to the PC, then run `make test M=m3` there
make remote M=m3 TARGET=lint
make remote M=m3 TARGET="bit program"
make remote M=m8 TARGET=term      # interactive UART terminal over ssh -t
make remote-waves M=m3 T=counter  # copy the newest FST back and open it in Surfer on the Mac
```

First, on the Mac, create `local.mk` in the repo root (it's git-ignored) with
your PC's ssh host name:

```
REMOTE_HOST := <pc-host>
```

`make remote` then runs `ssh <pc-host> "bash -lc 'cd projects/sv-tutorial && make …'"`.
`REMOTE_DIR` (default `projects/sv-tutorial`) can be overridden the same way.

The rsync copies the Mac's working tree to the PC. It skips `.git`, `build`
and `.venv`, and it doesn't delete anything. So treat **one side as the
place you edit**. If you edit on the PC too, commit and pull before syncing
from the Mac, or the Mac's older copy will overwrite your PC edits.

An alternative that avoids syncing altogether is to open the PC's repo
directly with VS Code **Remote-SSH**; see below.

## Editor setup

`.vscode/` recommends three extensions:

- **Verilog-HDL/SystemVerilog/Bluespec SystemVerilog** (`mshr-h.veriloghdl`)
- **Remote - SSH**
- **Python**

The workspace settings point the extension at OSS CAD Suite's Verilator, so
every `.sv` file is linted with `-Wall` when you open or save it. (On a Mac,
`make setup` links Homebrew's Verilator into the same place.) Single-file lint uses
`-y` search paths that cover every module's `rtl/`, so a file that
instantiates your earlier modules still lints on its own. `make lint` is the
authoritative check.

---

## Module 1: Basics

[m1_basics/](m1_basics/README.md): modules, ports, `logic`, `assign`,
`always_comb`.

- **Build:** switches to LEDs, six basic gates (twice: with `assign` and with
  `always_comb`), and a 3-input majority vote.
- **Test:** you'll write one traditional SystemVerilog testbench (`initial`,
  `#delay`, `$display`) before moving to cocotb.
- **Board:** switches drive LEDs and gates.

## Module 2: Combinational building blocks

[m2_combinational/](m2_combinational/README.md): widths and truncation,
concatenation and replication, muxes, a parameterized adder, and a 7-segment
decoder. You'll also infer a latch on purpose and learn to recognise the
warnings. Then the FPGA Programming Handbook's chapter 3 calculator: a
leading-one detector four ways (`unique`/`priority case`, for loops,
generate), a ones counter, signed add/subtract, and a multiplier.

- **Board:** one bitstream per design (`make bit M=m2 B=adder`, `B=mux`,
  `B=bits`, `B=seg`, `B=prio`, `B=lod`, `B=calc`). This is the first full
  Vivado build.

## Module 3: Sequential logic

[m3_sequential/](m3_sequential/README.md): `always_ff`, nonblocking vs
blocking assignment (seen in a waveform), reset, enables, counters, and
clock-enable generators instead of divided clocks. Then your m2 calculator
gets a register, so its result stays on the LEDs.

- **Board:** blinky, a 1 Hz toggle, and a seconds counter (`B=top`); the
  calculator with memory (`B=calc`); a calculator that remembers the
  operation instead (`B=alt_calc`).

## Module 4: Real-world inputs

[m4_inputs/](m4_inputs/README.md): metastability and the two-flop
synchronizer, a debouncer, and an edge detector, tested against a simulated
bouncy button.

- **Board:** a button-press counter, with a switch that bypasses the
  debouncer so you can see bouncing. Then the ILA, Vivado's on-chip logic
  analyzer, captures a real bounce (`make ila M=m4 B=top`).
- **Two clock domains:** an MMCM makes a second clock, and a counter crosses
  from 100 MHz to 65 MHz by Gray code and by handshake (`B=cdc`).

## Module 5: State machines

[m5_fsm/](m5_fsm/README.md): `typedef enum` states and Moore vs Mealy
outputs. You'll build a traffic light with a
pedestrian button, plus a PWM dimmer. Then the FPGA Programming Handbook's
chapter 5 pocket calculator: a package, a non-restoring divider state
machine, and the calculator FSM that waits for it.

- **Board:** the two RGB LEDs (`B=top`); the calculator on the LEDs
  (`B=calc`).

## Module 6: Memories

[m6_memory/](m6_memory/README.md): block RAM and distributed RAM, inferred
from your RTL. You'll build a RAM, a ROM loaded from a file, the RISC-V
register file, and a FIFO. These are the memories a CPU needs.

- **Board:** read and write a RAM with the switches (`B=ram`); a light show
  stored in a ROM (`B=show`).

## Module 7: 7-segment display

[m7_sevenseg/](m7_sevenseg/README.md): a multiplexed 8-digit driver
built from your earlier modules, plus binary-to-BCD conversion. Then the
module 5 calculator on the display.

- **Board:** hex or decimal display of the switches, and a seconds counter
  (`B=top`); the calculator with all 32 bits on the display (`B=calc`).

## Module 8: UART

[m8_uart/](m8_uart/README.md): TX, then RX, then echo, at 115200 baud through the onboard USB-UART bridge, with a
valid/ready handshake.

- **Board:** type in `make term` and see each character echoed and shown on
  the LEDs.

## Module 9: VGA

[m9_vga/](m9_vga/README.md): a 640×480@60 timing generator, colour bars, and
a moving square with signed velocity, using the board's 4 bits per channel.
The testbench grabs whole frames into PNGs.

- **Board:** any VGA monitor.

## Module 10: SPI accelerometer

[m10_spi_accel/](m10_spi_accel/README.md): an SPI mode-0 master and an ADXL362
controller FSM. Tilting the board moves the module-9 square.

- **Board:** tilt readings on the LEDs, and the square on VGA.

---

## Reading list

| Source | What for |
|---|---|
| Harris & Harris, *Digital Design and Computer Architecture, RISC-V Edition*, ch. 4 (and parts of ch. 3) | The SystemVerilog reference for this tutorial. Each module names the sections by topic. |
| [HDLBits](https://hdlbits.01xz.net/wiki/Problem_sets) | Short drills. Each module links specific problems (all links checked). |
| *The FPGA Programming Handbook*, 2nd ed. (Packt), [repo](https://github.com/PacktPublishing/The-FPGA-Programming-Handbook-Second-Edition) | Same board, same language. Chapters 2–5, 10 and 12 map onto modules 1–5 and 7–10, and part of chapter 6 onto module 6; [BOOK_ROADMAP.md](BOOK_ROADMAP.md) lists what the other chapters will add. Its code is complete solutions. The first edition's repo, [Learn-FPGA-Programming](https://github.com/PacktPublishing/Learn-FPGA-Programming), is the older *FPGA Programming for Beginners*. |
| [Project F](https://projectf.io/tutorials/) | VGA and graphics (module 9), and Nexys A7 blinky. |
| [ZipCPU](https://zipcpu.com/tutorial/) | Clock enables, synchronizers, debouncing, UART (modules 3, 4, 8). |
| [Nexys A7 reference manual](https://digilent.com/reference/programmable-logic/nexys-a7/reference-manual) | How every peripheral is wired. |
| [Verilator warnings](https://verilator.org/guide/latest/warnings.html) | What each lint warning means. |
| [cocotb runner docs](https://docs.cocotb.org/en/stable/runner.html) | How `run_sim` builds and runs tests. |

A RISC-V CPU is the natural next project, as its own repo: every piece of
this tutorial (FSMs, handshakes, UART for debug output, VGA for a display)
will come back there.
