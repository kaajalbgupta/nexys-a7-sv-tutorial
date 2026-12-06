// Task 2: colour bars.
//
// Eight vertical bars, BAR_W pixels wide, left to right:
//   white, yellow, cyan, green, magenta, red, blue, black
// Each channel is either 4'hF or 4'h0. Outside the active region (de = 0)
// the output MUST be black: monitors calibrate black level during blanking.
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
    // TODO(task 2): which bar is pixel sx in? Then a case on the bar index.
    // Look at the 3-bit binary pattern of {r on, g on, b on} for the bars in
    // order: is there a shortcut? (And does BAR_W = 80 make "which bar" cheap
    // or expensive in hardware? What if it were 64?)
    // sy is unused for now: add a feature that uses it if you like (a gradient
    // in the bottom quarter?).

    // ---- placeholder: delete once you write the real logic ----
    assign r = '0;
    assign g = '0;
    assign b = '0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, sx, sy, de, BAR_W[0]};
endmodule
