// test_pattern: eight vertical colour bars, BAR_W pixels wide, left to right:
//   white, yellow, cyan, green, magenta, red, blue, black
// Each channel is 4'hF or 4'h0. Black whenever de = 0.
module test_pattern #(
    parameter int BAR_W = 80
) (
    input  logic [9:0] sx,
    input  logic [9:0] sy,
    input  logic       de,
    output logic [3:0] r,
    output logic [3:0] g,
    output logic [3:0] b
);
    // TODO(task 2): implement the colour bars (spec in the header).
    // ---- placeholder: replace this block with your design ----
    assign {r, g, b} = '0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, sx, sy, de, BAR_W[0]};
    // ---- end placeholder ----
endmodule
