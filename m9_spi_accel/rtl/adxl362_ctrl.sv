// Task 2: ADXL362 accelerometer controller.
//
// ADXL362 SPI protocol (datasheet "SPI communications"; also used by the
// FPGA Programming Handbook's CH12 acl_top.sv on this board):
//   csn low, then:
//     write registers: 0x0A, <address>, <data>, <data>...   (address auto-increments)
//     read registers:  0x0B, <address>, <dummy>, <dummy>... (data comes back on miso
//                      during the dummy bytes; address auto-increments)
//   csn high ends the transaction.
//
// Registers used here:
//   0x2D POWER_CTL: write 0x02 to enter measurement mode (it powers up in standby)
//   0x08 XDATA, 0x09 YDATA: 8-bit signed acceleration (the top 8 bits of the
//        12-bit result). At the default +/-2 g range, 1 g is about 64 counts.
//
// Sequence: after reset, do the POWER_CTL write once. Then forever: every
// POLL_DIV clk cycles, read XDATA and YDATA in ONE transaction (0x0B, 0x08,
// dummy, dummy), then pulse `valid` for one cycle with the new values.
// Hold csn high for at least a few SPI clock periods between transactions.
module adxl362_ctrl #(
    parameter int CLK_DIV  = 16,           // passed to spi_master
    parameter int POLL_DIV = 1_000_000     // 100 Hz at 100 MHz
) (
    input  logic              clk,
    input  logic              rst,
    output logic              csn,
    output logic              sclk,
    output logic              mosi,
    input  logic              miso,
    output logic signed [7:0] accel_x,
    output logic signed [7:0] accel_y,
    output logic              valid
);
    // TODO(task 2): instantiate spi_master and drive it from an FSM.
    // Sketch the states first. For example: INIT_CMD, INIT_ADDR, INIT_DATA,
    // WAIT, RD_CMD, RD_ADDR, RD_X, RD_Y, DONE. How do you advance from
    // one byte to the next? (Look at spi_master's done pulse.)
    // Question: which state(s) hold csn low, and does csn go high between
    // the init write and the first read?
    // Board-only extra: also read DEVID_AD (register 0x00) once at start-up
    // and show it on the LEDs. The datasheet says it reads 0xAD.

    // ---- placeholder: delete once you write the real logic ----
    assign csn     = 1'b1;
    assign sclk    = 1'b0;
    assign mosi    = 1'b0;
    assign accel_x = '0;
    assign accel_y = '0;
    assign valid   = 1'b0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, clk, rst, miso, CLK_DIV[0], POLL_DIV[0]};
endmodule
