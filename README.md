# sv-tutorial

Hands-on SystemVerilog/FPGA tutorial for the Digilent Nexys A7-100T.
Start with **[TUTORIAL.md](TUTORIAL.md)**. Works on Ubuntu and on Apple silicon Macs
(board builds need Vivado, so Ubuntu only).

```
make setup              # once: tools (user-level), .venv with cocotb, then `make doctor`
make lint  M=m1         # verilator --lint-only -Wall
make test  M=m1         # cocotb + pytest (tests fail until you finish the RTL)
make waves M=m1         # newest waveform in Surfer
make bit   M=m2         # Vivado batch build -> build/<module>/vivado/
make program M=m2       # load the bitstream over JTAG
make help               # everything else
```
