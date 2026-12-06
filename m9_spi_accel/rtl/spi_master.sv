// Task 1: SPI master, mode 0, one byte per transfer, MSB first.
//
// Mode 0 (CPOL = 0, CPHA = 0):
//   - sclk idles LOW
//   - both sides put a new bit on their output while sclk is low (on the
//     falling edge, or before the first rising edge)
//   - both sides sample on the RISING edge of sclk
//
//            ____      ____      ____             ____
//   sclk ___|    |____|    |____|    |__ ... ____|    |____
//   mosi  X  b7      X  b6      X  b5       ...  X  b0  X
//   miso  X  b7      X  b6      X  b5       ...  X  b0  X
//                ^ sample   ^ sample  ...            ^ sample
//
// Each half of an sclk period lasts CLK_DIV clk cycles. Board default: 16 ->
// sclk = 100 MHz / 32 = 3.125 MHz. Chip select is NOT handled here: the
// controller (task 2) holds csn low around a multi-byte transaction.
//
// Handshake: pulse `start` for one cycle while busy = 0 with tx_byte set.
// busy stays 1 until the byte is done; `done` pulses for one cycle at the
// end, with the received byte in rx_byte.
module spi_master #(
    parameter int CLK_DIV = 16
) (
    input  logic       clk,
    input  logic       rst,
    input  logic       start,
    input  logic [7:0] tx_byte,
    output logic [7:0] rx_byte,
    output logic       busy,
    output logic       done,
    output logic       sclk,
    output logic       mosi,
    input  logic       miso
);
    // TODO(task 1): a divider counter, a bit counter, a TX shift register and
    // an RX shift register. Questions:
    //   - When exactly must mosi show b7: before the first rising edge, or on it?
    //   - On which clk cycle do you sample miso, and do you need to
    //     synchronize miso? (Who generates the clock that miso is aligned to?)
    //   - Where does sclk end up after the 8th bit?

    // ---- placeholder: delete once you write the real logic ----
    assign rx_byte = '0;
    assign busy    = 1'b0;
    assign done    = 1'b0;
    assign sclk    = 1'b0;
    assign mosi    = 1'b0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, clk, rst, start, tx_byte, miso, CLK_DIV[0]};
endmodule
