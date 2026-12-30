// uart_rx: UART receiver, 8N1, CLKS_PER_BIT clock cycles per bit.
// rx is asynchronous (it comes from another chip). For each frame received,
// pulse valid for one cycle with the byte in data. If the stop bit is 0,
// pulse frame_err instead. A low glitch on an idle line must not produce a
// byte.
module uart_rx #(
    parameter int CLKS_PER_BIT = 868
) (
    input  logic       clk,
    input  logic       rst,
    input  logic       rx,
    output logic [7:0] data,
    output logic       valid,
    output logic       frame_err
);
    // TODO(task 2): implement the receiver (spec in the header).
    // ---- placeholder: replace this block with your design ----
    assign data      = '0;
    assign valid     = 1'b0;
    assign frame_err = 1'b0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, clk, rst, rx, CLKS_PER_BIT[0]};
    // ---- end placeholder ----
endmodule
