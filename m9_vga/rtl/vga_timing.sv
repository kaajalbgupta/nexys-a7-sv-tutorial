// vga_timing: VGA timing generator (640x480 @ 60 Hz by default).
//
//   horizontal, in pixels:  | ACTIVE 640 | FP 16 | SYNC 96 | BP 48 |  = 800
//   vertical,   in lines:   | ACTIVE 480 | FP 10 | SYNC  2 | BP 33 |  = 525
//
// Conventions (the tests check them):
//   - sx = 0..H_TOTAL-1, sy = 0..V_TOTAL-1; (0,0) is the top-left visible
//     pixel; active region first, then FP, SYNC, BP
//   - the counters advance only on cycles where pix_en = 1
//   - de = 1 when (sx, sy) is in the active region
//   - hsync = 0 during the SYNC pixels of every line, vsync = 0 during the
//     SYNC lines (active-low, as 640x480 requires)
//   - frame_start = 1 in exactly one clk cycle per frame: the pix_en cycle
//     where sx == 0 and sy == 0
module vga_timing #(
    parameter int H_ACTIVE = 640, parameter int H_FP = 16, parameter int H_SYNC = 96, parameter int H_BP = 48,
    parameter int V_ACTIVE = 480, parameter int V_FP = 10, parameter int V_SYNC = 2,  parameter int V_BP = 33
) (
    input  logic       clk,
    input  logic       rst,
    input  logic       pix_en,
    output logic [9:0] sx,
    output logic [9:0] sy,
    output logic       de,
    output logic       hsync,
    output logic       vsync,
    output logic       frame_start
);
    // TODO(task 1): implement the timing generator (spec in the header).
    // ---- placeholder: replace this block with your design ----
    assign {sx, sy} = '0;
    assign de          = 1'b0;
    assign hsync       = 1'b1;
    assign vsync       = 1'b1;
    assign frame_start = 1'b0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, clk, rst, pix_en, H_ACTIVE[0], H_FP[0], H_SYNC[0], H_BP[0],
                             V_ACTIVE[0], V_FP[0], V_SYNC[0], V_BP[0]};
    // ---- end placeholder ----
endmodule
