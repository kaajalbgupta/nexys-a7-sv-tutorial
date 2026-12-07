// counter: up-counter with synchronous reset and count enable.
//   rst = 1 -> count = 0
//   en  = 1 -> count = count + 1, wrapping from 2**WIDTH-1 to 0
//   else    -> count holds
module counter #(
    parameter int WIDTH = 8
) (
    input  logic             clk,
    input  logic             rst,
    input  logic             en,
    output logic [WIDTH-1:0] count
);
    // TODO(task 3): one always_ff block. Delete the placeholder block below.
    // ---- placeholder: replace this block with your design ----
    assign count = '0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, clk, rst, en};
    // ---- end placeholder ----
endmodule
