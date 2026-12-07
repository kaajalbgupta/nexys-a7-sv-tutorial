// reg_en: a WIDTH-bit register with synchronous reset and enable.
// On every rising edge of clk:
//   rst = 1         -> q becomes 0
//   else en = 1     -> q becomes d
//   else            -> q keeps its value
module reg_en #(
    parameter int WIDTH = 8
) (
    input  logic             clk,
    input  logic             rst,
    input  logic             en,
    input  logic [WIDTH-1:0] d,
    output logic [WIDTH-1:0] q
);
    // TODO(task 1): one always_ff block on the rising edge of clk.
    // Delete the placeholder block below.
    // ---- placeholder: replace this block with your design ----
    assign q = '0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, clk, rst, en, d};
    // ---- end placeholder ----
endmodule
