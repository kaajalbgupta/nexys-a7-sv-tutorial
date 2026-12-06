// Task 3: an up-counter with synchronous reset and count enable.
//
//   rst = 1 -> count = 0
//   en  = 1 -> count = count + 1 (wraps from 2**WIDTH-1 to 0)
//   else    -> count holds
module counter #(
    parameter int WIDTH = 8
) (
    input  logic             clk,
    input  logic             rst,
    input  logic             en,
    output logic [WIDTH-1:0] count
);
    // TODO(task 3): one always_ff. Does wrapping need any extra code? (What
    // is 8'hFF + 1 in 8 bits?) Lint will complain about `count + 1`'s width;
    // how do you write a WIDTH-bit 1?

    // ---- placeholder: delete once you write the real logic ----
    assign count = '0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, clk, rst, en};
endmodule
