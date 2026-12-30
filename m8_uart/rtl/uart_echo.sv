// uart_echo: every byte received on rx is sent back on tx, with no bytes
// lost even when frames arrive back-to-back. last_byte holds the most
// recently received byte.
module uart_echo #(
    parameter int CLKS_PER_BIT = 868
) (
    input  logic       clk,
    input  logic       rst,
    input  logic       rx,
    output logic       tx,
    output logic [7:0] last_byte
);
    // TODO(task 3): implement the echo (spec in the header).
    // ---- placeholder: replace this block with your design ----
    assign tx        = 1'b1;
    assign last_byte = '0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, clk, rst, rx, CLKS_PER_BIT[0]};
    // ---- end placeholder ----
endmodule
