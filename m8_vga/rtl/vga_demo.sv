// Task 4: put it together.
//
//   strobe_gen (pixel enable, every PIX_DIV clocks) -> vga_timing
//   vga_timing -> test_pattern and moving_square -> mux on `mode` -> outputs
//
// mode = 0: colour bars, mode = 1: moving square.
// The outputs vga_* / hsync / vsync go straight to the VGA connector pins in
// the board top. de is brought out for the frame-capture test.
module vga_demo #(
    parameter int PIX_DIV = 4   // 100 MHz / 4 = 25 MHz pixel rate; 1 in simulation
) (
    input  logic              clk,
    input  logic              rst,
    input  logic              mode,
    input  logic signed [3:0] vel_x,
    input  logic signed [3:0] vel_y,
    output logic [3:0]        vga_r,
    output logic [3:0]        vga_g,
    output logic [3:0]        vga_b,
    output logic              hsync,
    output logic              vsync,
    output logic              de
);
    // TODO(task 4): instantiate and connect. Questions:
    //   - If vga_timing's outputs are registered and your colour logic is
    //     combinational from sx/sy, are the colours lined up with hsync/vsync?
    //     If not, which signals need an extra register stage?
    //   - Should the final vga_* outputs be registered? (What do glitches on a
    //     DAC input look like on screen?)

    // ---- placeholder: delete once you write the real logic ----
    assign {vga_r, vga_g, vga_b} = 12'h000;
    assign hsync = 1'b1;
    assign vsync = 1'b1;
    assign de    = 1'b0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, clk, rst, mode, vel_x, vel_y, PIX_DIV[0]};
endmodule
