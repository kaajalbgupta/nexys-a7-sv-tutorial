// pwm: out is 1 for `duty` clock cycles out of every 2**WIDTH cycles.
module pwm #(
    parameter int WIDTH = 8
) (
    input  logic             clk,
    input  logic             rst,
    input  logic [WIDTH-1:0] duty,
    output logic             out
);
    // TODO(task 3)
    // ---- placeholder: replace this block with your design ----
    assign out = 1'b0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, clk, rst, duty};
    // ---- end placeholder ----
endmodule
