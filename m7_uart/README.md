# Module 7: UART

## Why

A UART is the simplest way for your FPGA to talk to a computer. There's no
shared clock: both sides agree on a bit rate (115200 baud here). The
transmitter sends a start bit, 8 data bits LSB first, and a stop bit. The
receiver recovers the timing from the falling edge of the start bit. The
Nexys A7's second FT2232 channel is a USB-UART bridge, so you'll be typing
into your design from a terminal by the end of the module.

It pulls together everything so far:

- an FSM (module 5)
- counters as timers (module 3)
- a shift register
- a synchronizer for the incoming line (module 4)
- a **valid/ready handshake** between modules. You'll use this pattern
  everywhere from now on, including in the CPU project.

The receiver is the instructive half. You have to decide *where* to sample
each bit, and you'll measure how much baud-rate mismatch your design
tolerates.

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

The tests run at `CLKS_PER_BIT = 8` so a frame is 80 clock cycles. The board
uses 868. `tb/uart_model.py` is a complete bit-level UART:

- `uart_send` drives a frame
- `uart_recv` decodes one frame
- `UartMonitor` decodes a line in the background

1. **Transmitter** (`rtl/uart_tx.sv`, `tb/test_uart_tx.py`).
   *Purpose:* an FSM, timers, a shift register, and a valid/ready handshake.
   Verify all 256 bytes back-to-back, and that changing `data` mid-frame
   doesn't corrupt anything.
2. **Receiver** (`rtl/uart_rx.sv`, `tb/test_uart_rx.py`).
   *Purpose:* recover timing from the data itself, and reject glitches and
   bad frames. Measure your receiver's baud-error tolerance with the `skew`
   argument and compare it with your back-of-envelope estimate.
3. **Echo** (`rtl/uart_echo.sv`, `tb/test_uart_echo.py`).
   *Purpose:* compose two modules with a handshake. Expect the back-to-back
   test to fail the first time you wire `rx` straight into `tx`. Before
   fixing anything, look at the waves around a lost byte: when does `rx`
   say "valid", and is `tx` ready at that moment? One register's worth of
   buffering is enough when both sides run at the same nominal rate. Can you
   see why?
4. **Stretch: a FIFO.** Replace the single buffer with a small FIFO, as in
   ZipCPU lesson 10. When does a 1-byte buffer stop being enough? (Think
   about a PC whose baud clock is 1% fast.)

## Check yourself

- Why does the receiver sample in the middle of each bit? What baud-rate
  error does that let you tolerate across a 10-bit frame?
- `rx` passes through a synchronizer, which delays it by 2 cycles. Does that
  shift where you sample? Does it matter at 868 clocks per bit?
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
