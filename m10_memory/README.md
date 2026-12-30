# Module 10: Memories

## Why

So far, everything your designs remember has been in a handful of flip-flops.
That doesn't scale: a few kilobytes would use up a large share of the chip.
FPGAs have dedicated memory for this, in two forms:

- **Block RAM**: large blocks, set apart from the logic. Reads are
  *synchronous*: you give it an address, and the data comes out after the
  next clock edge.
- **Distributed RAM**: small memories built out of LUTs. Reads can be
  *combinational*: the data comes out in the same cycle.

You don't pick one by name. You describe a memory in SystemVerilog, and
Vivado **infers** which kind can do what you described.

This is the last piece you need for a CPU: instructions sit in a memory, data
sits in another, and the register file is a third, small one. You only need
modules 1–5 for this module, so you can do it before 6–9.

## Read / Watch

- **Harris & Harris**, chapter 5, the section on memory arrays: RAM, ROM,
  register files, and memory in SystemVerilog.
- **ZipCPU**, the [beginner's tutorial](https://zipcpu.com/tutorial/): the
  lessons "Using FPGA block RAM" and "Building a FIFO for our serial port".
- **Project F**, [Initialize Memory in Verilog](https://projectf.io/posts/initialize-memory-in-verilog/):
  `$readmemh` and its file format.
- ***The FPGA Programming Handbook* (2nd ed.)**, chapter 6: block RAM
  (pp. 201–211) and FIFOs (pp. 223–229).
- **For reference:**
  [UG901](https://docs.amd.com/r/en-US/ug901-vivado-synthesis), Vivado's
  synthesis guide, says which code infers which memory (it includes complete
  RAM and ROM examples; read those afterwards).
  [UG473](https://docs.amd.com/v/u/en-US/ug473_7Series_Memory_Resources)
  describes the block RAM itself.

## Tasks

1. **RAM** (`rtl/ram_sdp.sv`): one write port and one read port. Implement it
   and prove it with tests.
2. **ROM** (`rtl/rom_sync.sv`): contents loaded from a file. Implement it and
   prove it with tests.
3. **Register file** (`rtl/regfile.sv`): the one your CPU will use.
   Implement it and prove it with tests.
4. **FIFO** (`rtl/fifo.sv`): a queue with valid/ready on both sides.
   Implement it and prove it with tests.
5. **Stretch:** after module 7, put your FIFO between `uart_rx` and `uart_tx`.
   What does the echo survive now that it didn't before?

For each task, agree the test cases before the tests are written.

## Running the testbench

```
make lint M=m10
make test M=m10                # or T=ram, T=rom, T=regfile, T=fifo
make waves M=m10 T=fifo
```

Each test file has one smoke check and helpers such as `write`/`read` and
`push`/`pop`. The ROM test loads `board/show.mem`, the same file the board
uses.

## Check yourself

- Vivado can build one of `ram_sdp` and `regfile` from block RAM, but not the
  other. Which line of the spec decides that?
- Why does none of the three memories have a reset?
- The register file has two read ports. Where in an instruction like
  `add x3, x1, x2` does that come from?
- A FIFO's read and write pointers are equal. Is it full or empty? How does
  your design tell?
- In a CPU that fetches from `rom_sync`, when does the instruction arrive
  compared with the program counter?

## On the board

```
make bit M=m10 B=ram  && make program M=m10 B=ram
make bit M=m10 B=show && make program M=m10 B=show
```

- **`B=ram`**: SW8–SW15 set the address and SW0–SW7 the data. BTNC writes.
  LED0–LED7 show what's stored at that address. Write to a few addresses, then
  go back and look.
- **`B=show`**: a counter steps through the ROM and each word lights the
  LEDs. Edit `board/show.mem`, rebuild, and the show changes. With a program
  counter for the counter and instructions for the words, that's how a CPU
  fetches its program.

After each build, open `utilization.rpt` in `build/m10_memory/vivado/<top>/`
and find your memory. Did Vivado use block RAM or LUTs? Did you expect that?
