// Board top: the module 5 calculator on the 8-digit display.
//   make bit M=m7 B=calc
// (The FPGA Programming Handbook's chapter 4 challenge, on chapter 5's
// calculator.)
//
//   SW[15:0]   the number you're entering (unsigned)
//   BTNL  +    BTNR  -    BTNU  *    BTND  /    BTNC  =
//   CPU_RESETN (red button) clears
//   display    the full 32-bit result in hex, with leading zeros blanked:
//              42 shows as "      2A", 0 shows as "       0"
//   LED[15:0]  the number you're entering, so you can check the switches
//
// Leading zeros: digit i is blank when it and every digit to its left are
// 0. Digit 0 is never blank.
module m7_calc #(
    parameter int REFRESH_DIV   = 100_000,     // the tests use small values
    parameter int STABLE_CYCLES = 1_000_000
) (
    input  logic        CLK100MHZ,
    input  logic        CPU_RESETN,
    input  logic [15:0] SW,
    input  logic        BTNC,
    input  logic        BTNU,
    input  logic        BTND,
    input  logic        BTNL,
    input  logic        BTNR,
    output logic [15:0] LED,
    output logic [7:0]  AN,
    output logic        CA, CB, CC, CD, CE, CF, CG, DP
);
    logic clk, rst;
    assign clk = CLK100MHZ;
    assign rst = ~CPU_RESETN;   // TODO(m4 task 5): use your reset synchronizer

    // {=, /, *, -, +}
    logic [4:0] btn_async, press, level;
    assign btn_async = {BTNC, BTND, BTNU, BTNR, BTNL};
    for (genvar i = 0; i < 5; i++) begin : g_btn
        button_pipeline #(.STABLE_CYCLES(STABLE_CYCLES)) u_btn (
            .clk, .rst, .btn_async(btn_async[i]), .bypass(1'b0),
            .level(level[i]), .press(press[i])
        );
    end

    logic [31:0] accum;
    logic        busy;
    calculator u_calc (
        .clk, .rst, .sw(SW),
        .op_add(press[0]), .op_sub(press[1]), .op_mult(press[2]),
        .op_div(press[3]), .op_eq(press[4]),
        .accum, .busy
    );
    assign LED = SW;

    logic [7:0] blank;
    // TODO(task 3): blank the leading zeros (spec in the header).
    // ---- placeholder: replace this block with your design ----
    assign blank = '0;
    // ---- end placeholder ----

    logic [6:0] seg_n;
    sevenseg_mux #(.REFRESH_DIV(REFRESH_DIV)) u_disp (
        .clk, .rst, .value(accum), .blank, .dp(8'b0), .an_n(AN), .seg_n, .dp_n(DP)
    );
    assign {CG, CF, CE, CD, CC, CB, CA} = seg_n;

    logic unused;
    assign unused = &{1'b0, level, busy};
endmodule
