// moving_square: a SIZE x SIZE square with its top-left corner at
// (pos_x, pos_y).
//   - after reset the square is centred: ((H_RES-SIZE)/2, (V_RES-SIZE)/2)
//   - on each frame_start, the position moves by the SIGNED (vel_x, vel_y),
//     clamped so the square stays fully on screen
//   - colour: SQ_COLOR inside the square, BG_COLOR elsewhere, black when
//     de = 0 ({r,g,b}, 4 bits each)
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
    input  logic signed [3:0] vel_x,       // pixels per frame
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
    // TODO(task 3): implement the moving square (spec in the header).
    // ---- placeholder: replace this block with your design ----
    assign {pos_x, pos_y} = '0;
    assign {r, g, b} = 12'h000;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, clk, rst, frame_start, vel_x, vel_y, sx, sy, de,
                             H_RES[0], V_RES[0], SIZE[0], SQ_COLOR, BG_COLOR};
    // ---- end placeholder ----
endmodule
