// Board top: a calculator that remembers the OPERATION instead of the result.
//   make bit M=m3 B=alt_calc
//
// m3_calc freezes the result when you let go of the button. This one keeps
// the result live instead: press a button once to choose the operation, let
// go, and the LEDs then follow the switches as you flip them.
//   - while any of the five buttons is held, remember which buttons are held
//     (all of them, so m2's priority order still decides between them)
//   - when no button is held, keep the remembered buttons
//   - LED = the m2 calculator applied to the current SW and the remembered
//     buttons, so a switch change shows up without pressing anything
//   - CPU_RESETN (the red button) forgets the operation, so LED = 0 until
//     the next press
// SW[15:8] = A, SW[7:0] = B, and the buttons are as in m2's B=calc.
module m3_alt_calc (
    input  logic        CLK100MHZ,
    input  logic        CPU_RESETN,
    input  logic [15:0] SW,
    input  logic        BTNC,
    input  logic        BTNU,
    input  logic        BTND,
    input  logic        BTNL,
    input  logic        BTNR,
    output logic [15:0] LED
);
    logic clk, rst;
    assign clk = CLK100MHZ;
    // CPU_RESETN and the buttons are asynchronous to clk (module 4 revisits this).
    assign rst = ~CPU_RESETN;

    logic any_button_pressed;
    assign any_button_pressed = BTNC | BTNU | BTND | BTNL | BTNR;
    logic[4:0] buttons_pressed;
    assign buttons_pressed = {BTNC, BTNU, BTND, BTNL, BTNR};
    logic[4:0] last_button_pressed;
    reg_en #(.WIDTH(5)) u_last_button_press(.clk, .rst, .en(any_button_pressed), .d(buttons_pressed), .q(last_button_pressed));

    logic btnc, btnu, btnd, btnl, btnr;
    assign {btnc, btnu, btnd, btnl, btnr} = last_button_pressed;
    m2_calc u_calc(.SW, .BTNC(btnc), .BTNU(btnu), .BTND(btnd), .BTNL(btnl), .BTNR(btnr), .LED);
endmodule
