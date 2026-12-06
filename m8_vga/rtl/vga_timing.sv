// Task 1: VGA timing generator.
//
// A VGA monitor draws the picture like a CRT beam: left to right along a
// line, top to bottom over the lines. Each line and each frame has a visible
// part followed by blanking (front porch, sync pulse, back porch):
//
//   horizontal, in pixels:  | ACTIVE 640 | FP 16 | SYNC 96 | BP 48 |  = 800
//   vertical,   in lines:   | ACTIVE 480 | FP 10 | SYNC  2 | BP 33 |  = 525
//
// 800 x 525 x 60 Hz = 25.2 MHz pixel clock. You'll use a 25 MHz pixel ENABLE
// (one clk cycle in four at 100 MHz). Monitors accept the 0.8% difference.
//
// Conventions in this tutorial (the tests check them):
//   - sx, sy count from 0 at the top-left visible pixel. sx = 0..H_TOTAL-1,
//     sy = 0..V_TOTAL-1. Active region first, then FP, SYNC, BP.
//   - Counters advance only on cycles where pix_en = 1.
//   - de ("display enable") = 1 when (sx, sy) is in the active region.
//   - For 640x480 both syncs are ACTIVE-LOW: hsync = 0 during the SYNC part
//     of every line; vsync = 0 during the SYNC lines (the whole line).
//   - frame_start = 1 in exactly one clk cycle per frame: the pix_en cycle
//     where sx == 0 and sy == 0.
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
    // TODO(task 1): two counters (sx wraps at H_TOTAL and then advances sy),
    // and four outputs computed from them.
    // Questions:
    //   - Write H_TOTAL and the sync start/end positions as localparams
    //     derived from the parameters. Which pixel is the first sync pixel?
    //   - Are the outputs combinational from sx/sy, or registered? If
    //     registered, they're one pixel late relative to sx/sy. Does that
    //     matter, as long as all of them are late by the same amount?
    //   - After reset, where do the counters start?

    // ---- placeholder: delete once you write the real logic ----
    assign sx          = '0;
    assign sy          = '0;
    assign de          = 1'b0;
    assign hsync       = 1'b1;
    assign vsync       = 1'b1;
    assign frame_start = 1'b0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, clk, rst, pix_en, H_ACTIVE[0], H_FP[0], H_SYNC[0], H_BP[0],
                             V_ACTIVE[0], V_FP[0], V_SYNC[0], V_BP[0]};
endmodule
