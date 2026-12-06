// Board wrapper for module 8: VGA output (4 bits per colour on the Nexys A7).
//   SW[15]   = 0: colour bars, 1: moving square
//   SW[3:0]  = vel_x (signed, pixels per frame); SW[7:4] = vel_y
// Connect a VGA monitor (or a VGA-to-HDMI adapter) to the VGA port.
module m8_top (
    input  logic        CLK100MHZ,
    input  logic        CPU_RESETN,
    input  logic [15:0] SW,
    output logic [3:0]  VGA_R,
    output logic [3:0]  VGA_G,
    output logic [3:0]  VGA_B,
    output logic        VGA_HS,
    output logic        VGA_VS
);
    logic clk, rst;
    assign clk = CLK100MHZ;
    assign rst = ~CPU_RESETN;   // replace with your module-4 reset synchronizer

    logic de;
    vga_demo #(.PIX_DIV(4)) u_vga (
        .clk, .rst,
        .mode (SW[15]),
        .vel_x(SW[3:0]),
        .vel_y(SW[7:4]),
        .vga_r(VGA_R), .vga_g(VGA_G), .vga_b(VGA_B),
        .hsync(VGA_HS), .vsync(VGA_VS),
        .de
    );

    logic unused;
    assign unused = &{1'b0, de, SW[14:8]};
endmodule
