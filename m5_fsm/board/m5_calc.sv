// Board top: the pocket calculator.  make bit M=m5 B=calc
//   SW[15:0]   the number you're entering (unsigned)
//   BTNL  +    BTNR  -    BTNU  *    BTND  /    BTNC  =
//   CPU_RESETN (red button) clears
//   LED[15:0]  the low 16 bits of the result; module 6 shows all 32 bits on
//              the 7-segment display
// Every button goes through your module-4 button_pipeline, so each press is
// one clean 1-cycle pulse.
module m5_calc (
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
    assign rst = ~CPU_RESETN;   // replace with your module-4 reset synchronizer

    // {=, /, *, -, +}
    logic [4:0] btn_async, press, level;
    assign btn_async = {BTNC, BTND, BTNU, BTNR, BTNL};
    for (genvar i = 0; i < 5; i++) begin : g_btn
        button_pipeline #(.STABLE_CYCLES(1_000_000)) u_btn (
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
    assign LED = accum[15:0];

    logic unused;
    assign unused = &{1'b0, level, accum[31:16], busy};
endmodule
