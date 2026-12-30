// Board wrapper for module 3.
//   LED[0]    blinky: the top bit of a free-running 27-bit counter
//   LED[1]    (task 5) toggles once per second
//   LED[15:8] seconds counter: an 8-bit counter enabled by the 1 Hz tick
//   CPU_RESETN (red button) resets everything
module m3_top (
    input  logic        CLK100MHZ,
    input  logic        CPU_RESETN,
    output logic [15:0] LED
);
    logic clk, rst;
    assign clk = CLK100MHZ;
    // CPU_RESETN is active-low and asynchronous to clk (module 4 revisits this).
    assign rst = ~CPU_RESETN;

    // Blinky: the top bit of a free-running counter.
    logic [26:0] free_count;
    counter #(.WIDTH(27)) u_free (.clk, .rst, .en(1'b1), .count(free_count));
    assign LED[0] = free_count[26];

    // 1 Hz clock enable.
    logic tick_1hz;
    strobe_gen #(.DIV(100_000_000)) u_1hz (.clk, .rst, .tick(tick_1hz));

    // Seconds counter.
    counter #(.WIDTH(8)) u_seconds (.clk, .rst, .en(tick_1hz), .count(LED[15:8]));

    // TODO(task 5): make LED[1] toggle once per second.
    // ---- placeholder: replace this block with your design ----
    assign LED[1] = 1'b0;
    logic unused_tick;
    assign unused_tick = tick_1hz;
    // ---- end placeholder ----

    assign LED[7:2] = '0;

    logic unused_bits;
    assign unused_bits = &{1'b0, free_count[25:0]};
endmodule
