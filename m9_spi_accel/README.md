# Module 9: SPI and the accelerometer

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
the sensor and polls it. Finally you'll wire it into your module-8 VGA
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

`tb/spi_models.py` is complete:

- `SpiByteSlave` exchanges single bytes.
- `Adxl362Model` acts like the sensor's SPI register interface. It records
  every transaction and flags protocol violations. In standby, its data
  registers read 0 until POWER_CTL is written, as the real part's do.

1. **SPI master** (`rtl/spi_master.sv`, `tb/test_spi_master.py`).
   *Purpose:* a protocol where *you* generate the clock. You need to get
   which edge drives and which edge samples exactly right. Tests run at
   `CLK_DIV = 4`.
2. **ADXL362 controller** (`rtl/adxl362_ctrl.sv`, `tb/test_adxl362_ctrl.py`).
   *Purpose:* an FSM that drives another module through a handshake
   (`start`/`done`). It covers multi-byte transactions with chip select and a
   one-time initialisation. Check the exact transactions, the signs of the
   readings, and the polling rate.
3. **Tilt to velocity** (`rtl/tilt_to_velocity.sv`, `tb/test_tilt_to_velocity.py`).
   *Purpose:* signed arithmetic again: arithmetic shifts, clamping, and a
   deadzone.
4. **On the board**: debug with the LEDs first. Flat on the desk, `accel_x`
   and `accel_y` should be near 0. Tilt the board 90° and one of them should
   read about ±64 (1 g at ±2 g range). Only then connect the monitor. Stretch
   goal: read DEVID_AD at start-up and show it on the LEDs, which is the
   classic "is the bus working at all?" check.

## Check yourself

- In SPI mode 0, why does the master change MOSI on the *falling* edge?
- Why doesn't MISO need a two-flop synchronizer, when the UART's RX line did?
- The square moves once per frame, but the accelerometer is read at 100 Hz.
  What would you need to change if they had to be in step?

## On the board

```
make bit M=m9 && make program M=m9
```

- LED0–LED7 show `accel_x` and LED8–LED15 show `accel_y` (signed).
- With a monitor on the VGA port, tilt the board and the square slides.
- If an axis is backwards, negate it in `board/m9_top.sv`.

This top reuses modules 3 and 8. If the
picture is wrong, run `make test M=m8` first.
