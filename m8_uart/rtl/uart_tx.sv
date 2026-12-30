// uart_tx: UART transmitter, 8N1, one bit every CLKS_PER_BIT clock cycles.
//
//   idle(1) | start(0) | d0 d1 d2 d3 d4 d5 d6 d7 | stop(1) | idle(1) ...
//                         LSB first
//
// Handshake: `data` is accepted on a cycle where valid && ready. ready is 1
// while idle and 0 from the accepting cycle until the stop bit has been
// fully sent. tx is 1 whenever no frame is being sent, including after reset.
module uart_tx #(
    parameter int CLKS_PER_BIT = 868     // 100 MHz / 115200 baud
) (
    input  logic       clk,
    input  logic       rst,
    input  logic [7:0] data,
    input  logic       valid,
    output logic       ready,
    output logic       tx
);
    // TODO(task 1): implement the transmitter (spec in the header).
    // ---- placeholder: replace this block with your design ----
    assign ready = 1'b0;
    assign tx    = 1'b0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, clk, rst, data, valid, CLKS_PER_BIT[0]};
    // ---- end placeholder ----
endmodule
