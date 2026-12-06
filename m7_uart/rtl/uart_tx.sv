// Task 1: UART transmitter, 8N1 (8 data bits, no parity, 1 stop bit).
//
// Line format, one bit every CLKS_PER_BIT clock cycles:
//
//   idle(1) | start(0) | d0 d1 d2 d3 d4 d5 d6 d7 | stop(1) | idle(1) ...
//                         LSB first
//
// Handshake: the byte `data` is accepted on a cycle where valid && ready.
// ready is 1 while idle and 0 from the accepting cycle until the stop bit
// has been fully sent.
// At 100 MHz, 115200 baud -> CLKS_PER_BIT = 100e6 / 115200 = 868 (0.006% off).
module uart_tx #(
    parameter int CLKS_PER_BIT = 868
) (
    input  logic       clk,
    input  logic       rst,
    input  logic [7:0] data,
    input  logic       valid,
    output logic       ready,
    output logic       tx       // serial line, idle high
);
    // TODO(task 1): an FSM (IDLE, START, DATA, STOP: or fewer, if you see a
    // neater way), a baud counter, a bit index, and a shift register.
    // Questions:
    //   - Should tx come straight from a register? (What could a
    //     combinational glitch on tx look like to the receiver?)
    //   - Where do you capture `data`: why can't you keep reading the input
    //     port while sending?
    //   - After reset, before anything is sent, what must tx be?

    // ---- placeholder: delete once you write the real logic ----
    assign ready = 1'b0;
    assign tx    = 1'b0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, clk, rst, data, valid, CLKS_PER_BIT[0]};
endmodule
