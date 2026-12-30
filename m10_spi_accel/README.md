# Module 10: SPI and the accelerometer

## Why

SPI is the most common way an FPGA talks to other chips: sensors, flash
memory, ADCs, displays. It's simpler than a UART because the master sends
the clock along with the data, so there's no baud-rate guessing. The protocol
has four wires:

- **SCLK**: the master's clock
- **MOSI**: master out, slave in
- **MISO**: master in, slave out
- **CSN**: an active-low chip select that frames a transaction

The Nexys A7 has an **ADXL362** 3-axis accelerometer wired to the FPGA over
SPI. You'll build a byte-level SPI master, then a controller FSM that wakes
the sensor and polls it. Finally you'll wire it into your module-9 VGA
design so that tilting the board moves the square. It's the capstone: nearly
everything you've built so far is in the final design.

## Read / Watch

- **ADXL362 datasheet** (Analog Devices):
  <https://www.analog.com/media/en/technical-documentation/data-sheets/adxl362.pdf>.
  Read the *SPI communications* section (command bytes, multibyte
  transfers, SPI mode, timing) and the register map (POWER_CTL, XDATA,
  YDATA, DEVID_AD).
  ⚠️ I couldn't download the datasheet while building this module, so check
  the numbers below against it yourself. The command bytes (`0x0A` write,
  `0x0B` read), POWER_CTL = `0x2D` ← `0x02`, and 8-bit XDATA at `0x08` match
  the working accelerometer code in the Handbook's chapter 12. **DEVID_AD =
  0xAD** and the **maximum SCLK frequency** are from memory; confirm them.
- **Nexys A7 reference manual**, the *Accelerometer* section:
  <https://digilent.com/reference/programmable-logic/nexys-a7/reference-manual>
- ***The FPGA Programming Handbook* (2nd ed.)**, chapter 12, "Using the PMOD
  Connectors: SPI and UART":
  [spi.sv](https://github.com/PacktPublishing/The-FPGA-Programming-Handbook-Second-Edition/blob/main/CH12/SystemVerilog/hdl/spi.sv)
  and
  [acl_top.sv](https://github.com/PacktPublishing/The-FPGA-Programming-Handbook-Second-Edition/blob/main/CH12/SystemVerilog/hdl/acl_top.sv)
  read this exact accelerometer (complete solutions; read them afterwards).
- **Harris & Harris**: the chapter on embedded I/O systems has a section on
  SPI with timing diagrams for the clock polarity and phase modes.

## Tasks

1. **SPI master** (`rtl/spi_master.sv`): implement it and prove it correct.
2. **Accelerometer controller** (`rtl/adxl362_ctrl.sv`): implement it and
   prove it correct.
3. **Tilt to velocity** (`rtl/tilt_to_velocity.sv`): implement and test.
4. **Make the square respond to tilt on the board.** Work out yourself how
   to tell whether the sensor is talking to you at all.

## Running the testbench

```
make lint M=m10
make test M=m10                 # or T=spi, T=adxl, T=tilt
make waves M=m10 T=adxl
```

The tests use `CLK_DIV = 4` and, for the controller, `POLL_DIV = 2000`.
`tb/spi_models.py` is complete:

- `SpiByteSlave` exchanges single bytes (`next_reply` sets what it sends
  back).
- `Adxl362Model` acts like the sensor's SPI register interface:
  - `.regs` is its register file.
  - `.transactions` records every transaction as `(command, address,
    data bytes)`.
  - `.violations` lists protocol errors.
  - `.sclk_min_half_ns` is the shortest SCLK phase it saw.
  - In standby, its data registers read 0 until POWER_CTL is written, as
    the real part's do.

## Check yourself

- In SPI mode 0, on which edge does your master change MOSI, and why?
- Does MISO need a two-flop synchronizer? Compare with the UART's RX line.
- The square moves once per frame, but the accelerometer is read at 100 Hz.
  What would you need to change if they had to be in step?

## On the board

```
make bit M=m10 && make program M=m10
```

- LED0–LED7 show `accel_x` and LED8–LED15 show `accel_y` (signed).
- With a monitor on the VGA port, tilt the board and the square slides.
- If an axis is backwards, negate it in `board/m10_top.sv`.

This top reuses modules 3 and 9. If the
picture is wrong, run `make test M=m9` first.
