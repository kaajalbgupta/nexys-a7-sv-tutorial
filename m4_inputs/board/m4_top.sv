// Board wrapper for module 4: count button presses.
//   BTNC       button to count
//   SW[0]      1 = bypass the debouncer (watch the count jump by more than 1)
//   LED[15:0]  press count, binary (counter from module 3)
//   CPU_RESETN reset
module m4_top (
    input  logic        CLK100MHZ,
    input  logic        CPU_RESETN,
    input  logic        BTNC,
    input  logic [0:0]  SW,
    output logic [15:0] LED
);
    logic clk, rst;
    assign clk = CLK100MHZ;

    // TODO(task 5): CPU_RESETN is asynchronous too. Pass it through a sync2
    // before using it as the synchronous reset. (Hint: what is the reset
    // value right after power-up, before the synchronizer has filled?)
    assign rst = ~CPU_RESETN;

    logic press, level;
    button_pipeline #(.STABLE_CYCLES(1_000_000)) u_btn (
        .clk, .rst,
        .btn_async(BTNC),
        .bypass   (SW[0]),
        .level,
        .press
    );

    counter #(.WIDTH(16)) u_count (.clk, .rst, .en(press), .count(LED));

    logic unused_level;
    assign unused_level = level;
endmodule
