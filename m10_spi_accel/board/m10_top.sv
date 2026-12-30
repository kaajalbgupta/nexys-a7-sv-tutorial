// Board wrapper for module 10: tilt the board to move the VGA square.
//   ADXL362 on SPI (ACL_*), VGA as in module 9 (always in square mode)
//   LED[7:0] = accel_x, LED[15:8] = accel_y (signed, two's complement)
module m10_top (
    input  logic        CLK100MHZ,
    input  logic        CPU_RESETN,
    output logic        ACL_CSN,
    output logic        ACL_SCLK,
    output logic        ACL_MOSI,
    input  logic        ACL_MISO,
    output logic [15:0] LED,
    output logic [3:0]  VGA_R,
    output logic [3:0]  VGA_G,
    output logic [3:0]  VGA_B,
    output logic        VGA_HS,
    output logic        VGA_VS
);
    logic clk, rst;
    assign clk = CLK100MHZ;
    assign rst = ~CPU_RESETN;   // TODO(m4 task 5): use your reset synchronizer

    logic signed [7:0] accel_x, accel_y;
    logic              accel_valid;
    adxl362_ctrl #(.CLK_DIV(16), .POLL_DIV(1_000_000)) u_acl (
        .clk, .rst,
        .csn(ACL_CSN), .sclk(ACL_SCLK), .mosi(ACL_MOSI), .miso(ACL_MISO),
        .accel_x, .accel_y, .valid(accel_valid)
    );
    assign LED = {accel_y, accel_x};

    // TODO(task 4): get this working on the board.
    // If the square moves the wrong way on an axis, negate that axis here.
    logic signed [3:0] vel_x, vel_y;
    tilt_to_velocity u_tilt (.accel_x, .accel_y, .vel_x, .vel_y);

    logic de;
    vga_demo #(.PIX_DIV(4)) u_vga (
        .clk, .rst, .mode(1'b1), .vel_x, .vel_y,
        .vga_r(VGA_R), .vga_g(VGA_G), .vga_b(VGA_B),
        .hsync(VGA_HS), .vsync(VGA_VS), .de
    );

    logic unused;
    assign unused = &{1'b0, de, accel_valid};
endmodule
