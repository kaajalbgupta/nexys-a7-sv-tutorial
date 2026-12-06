# Module 7: UART

## Why

A UART is the simplest way for your FPGA to talk to a computer. There's no
shared clock: both sides agree on a bit rate (115200 baud here). Each frame
is a start bit, 8 data bits LSB first, and a stop bit. The Nexys A7's second
FT2232 channel is a USB-UART bridge, so you'll be typing into your design
from a terminal by the end of the module.

New here is the **valid/ready handshake** between modules. You'll use this
pattern everywhere from now on, including in the CPU project.

The receiver is the instructive half: it has to recover the sender's timing
from the data itself.

## Read / Watch

- **ZipCPU**, the [beginner's tutorial](https://zipcpu.com/tutorial/):
  - lesson 5, "Building hello world, using a serial port transmitter"
  - lesson 9, "Building the serial port receiver"
  - lesson 10, "Building a FIFO for our serial port", for the stretch task

  Also see the [wbuart32](https://github.com/ZipCPU/wbuart32) core and its
  README for a production-quality design.
- **Nexys A7 reference manual**, the *USB-UART Bridge (Serial Port)* section:
  <https://digilent.com/reference/programmable-logic/nexys-a7/reference-manual>
- ***The FPGA Programming Handbook* (2nd ed.)**, chapter 12, "Using the PMOD
  Connectors: SPI and UART". See
  [uart.sv](https://github.com/PacktPublishing/The-FPGA-Programming-Handbook-Second-Edition/blob/main/CH12/SystemVerilog/hdl/uart.sv)
  (a complete solution; read it afterwards).
- **Harris & Harris**: the UART is described in the chapter on embedded I/O
  systems (serial I/O, UART).

## Tasks

1. **Transmitter** (`rtl/uart_tx.sv`): implement it and prove it with tests.
2. **Receiver** (`rtl/uart_rx.sv`): implement it and prove it with tests.
   Find out how much baud-rate error it tolerates.
3. **Echo** (`rtl/uart_echo.sv`): meet its spec, including back-to-back
   frames.
4. **Stretch:** make the echo robust against a sender whose clock is
   slightly fast.

## Running the testbench

```
make lint M=m7
make test M=m7                 # or T=tx, T=rx, T=echo
make waves M=m7 T=echo
```

The tests use `CLKS_PER_BIT = 8` (an 80 ns bit at the 10 ns test clock).
`tb/uart_model.py` is a complete bit-level UART:

- `uart_send` / `uart_send_bytes` drive frames onto a line. `skew=1.02`
  sends 2% slow.
- `uart_recv` decodes one frame.
- `UartMonitor(line, bit_ns)` decodes everything on a line in the
  background (`.bytes`, `.errors`).

`tb/bytes_collector.py` collects `uart_rx`'s `valid`/`data`/`frame_err`
outputs. Every cocotb test has a 2 ms simulated-time limit, so a design that
never responds fails instead of hanging.

## Check yourself

- Where in each bit does your receiver sample, and what baud-rate error does
  that let it tolerate across a 10-bit frame?
- How does your receiver deal with `rx` being asynchronous?
- In a valid/ready handshake, who is allowed to wait for whom? What goes wrong
  if `valid` is allowed to depend combinationally on `ready` *and* vice versa?

## On the board

```
make bit M=m7 && make program M=m7
make term                      # pyserial miniterm at 115200; Ctrl-] quits
```

Type in the terminal. Each key comes back, and LED0–LED7 show its ASCII code.
For a stress test that sends 1000 random bytes and compares the echo:

```
.venv/bin/python m7_uart/board/echo_check.py
```

Over SSH from the Mac, `make remote M=m7 TARGET=term` gives you the
terminal remotely. On the PC, the UART is
`/dev/serial/by-id/*Digilent*-if01-port0` (currently `/dev/ttyUSB1`). You're
in the `dialout` group, so no sudo is needed.
