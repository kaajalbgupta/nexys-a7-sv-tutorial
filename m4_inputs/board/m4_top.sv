// Board wrapper for module 4: count button presses.
//   BTNC       button to count
//   SW[0]      1 = bypass the debouncer (watch the count jump by more than 1)
//   LED[15:0]  press count, binary (counter from module 3)
//   CPU_RESETN reset
//
// An ILA (Vivado's on-chip logic analyzer, task 6) watches btn_raw, level,
// press and count: make bit M=m4, then make ila M=m4. Its configuration is
// board/ila_m4.tcl.
module m4_top (
    input  logic        CLK100MHZ,
    input  logic        CPU_RESETN,
    input  logic        BTNC,
    input  logic [0:0]  SW,
    output logic [15:0] LED
);
    logic clk, rst;
    assign clk = CLK100MHZ;

    // ---- placeholder (task 5): replace with a properly synchronized reset ----
    assign rst = ~CPU_RESETN;
    // ---- end placeholder ----

    logic btn_raw;            // the pin, sampled as-is
    logic press, level;
    logic [15:0] count;
    assign btn_raw = BTNC;

    button_pipeline #(.STABLE_CYCLES(1_000_000)) u_btn (
        .clk, .rst,
        .btn_async(BTNC),
        .bypass   (SW[0]),
        .level,
        .press
    );

    counter #(.WIDTH(16)) u_count (.clk, .rst, .en(press), .count);
    assign LED = count;

    // The ILA only exists in Vivado (it's generated from board/ila_m4.tcl),
    // so Verilator skips it.
`ifndef VERILATOR
    ila_m4 u_ila (
        .clk   (clk),
        .probe0(btn_raw),
        .probe1(level),
        .probe2(press),
        .probe3(count)
    );
`endif

    logic unused_level;
    assign unused_level = &{1'b0, level, btn_raw};
endmodule
