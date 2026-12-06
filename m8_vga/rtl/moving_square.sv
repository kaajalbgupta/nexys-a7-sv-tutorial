// Task 3: a square that moves.
//
// The square is SIZE x SIZE pixels with its top-left corner at (pos_x, pos_y).
// Once per frame (on frame_start), the position moves by (vel_x, vel_y)
// pixels, which are SIGNED. The square must stay fully on screen: clamp the
// new position to 0 .. H_RES-SIZE and 0 .. V_RES-SIZE.
// After reset the square is centred.
// Colour: the square is SQ_COLOR, the background BG_COLOR ({r,g,b}, 4 bits
// each), black when de = 0.
module moving_square #(
    parameter int H_RES = 640,
    parameter int V_RES = 480,
    parameter int SIZE  = 32,
    parameter logic [11:0] SQ_COLOR = 12'hFC0,  // orange
    parameter logic [11:0] BG_COLOR = 12'h126   // dark blue
) (
    input  logic              clk,
    input  logic              rst,
    input  logic              frame_start,
    input  logic signed [3:0] vel_x,       // pixels per frame, -8..7
    input  logic signed [3:0] vel_y,
    input  logic [9:0]        sx,
    input  logic [9:0]        sy,
    input  logic              de,
    output logic [9:0]        pos_x,
    output logic [9:0]        pos_y,
    output logic [3:0]        r,
    output logic [3:0]        g,
    output logic [3:0]        b
);
    // TODO(task 3a): position registers, updated only when frame_start = 1.
    //   Signed arithmetic is the trap here. pos_x is unsigned; vel_x is
    //   signed. What does SystemVerilog do with `pos_x + vel_x`? Compute the
    //   new position in a wider *signed* intermediate, then clamp.
    //   Why update only on frame_start, and not whenever you like?
    // TODO(task 3b): the drawing logic: is (sx, sy) inside the square?

    // ---- placeholder: delete once you write the real logic ----
    assign pos_x = '0;
    assign pos_y = '0;
    assign {r, g, b} = 12'h000;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, clk, rst, frame_start, vel_x, vel_y, sx, sy, de,
                             H_RES[0], V_RES[0], SIZE[0], SQ_COLOR, BG_COLOR};
endmodule
