// vga_demo: complete VGA output. One pixel every PIX_DIV clock cycles
// (4 on the board = 25 MHz; 1 in simulation).
//   mode = 0: colour bars (test_pattern); mode = 1: moving square.
// Colours, hsync and vsync must line up with each other. de is brought out
// for the frame-capture test.
module vga_demo #(
    parameter int PIX_DIV = 4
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
    // TODO(task 4): put the timing, bars and square together (spec in the header).
    // ---- placeholder: replace this block with your design ----
    assign {vga_r, vga_g, vga_b} = 12'h000;
    assign hsync = 1'b1;
    assign vsync = 1'b1;
    assign de    = 1'b0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, clk, rst, mode, vel_x, vel_y, PIX_DIV[0]};
    // ---- end placeholder ----
endmodule
