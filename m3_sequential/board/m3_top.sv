// Board wrapper for module 3.
//   LED[0]    blinky: the top bit of a free-running 27-bit counter
//   LED[1]    TODO(task 5): toggles once per second, using the 1 Hz tick
//   LED[15:8] seconds counter: an 8-bit counter enabled by the 1 Hz tick
//   CPU_RESETN (red button) resets everything
module m3_top (
    input  logic        CLK100MHZ,
    input  logic        CPU_RESETN,
    output logic [15:0] LED
);
    logic clk, rst;
    assign clk = CLK100MHZ;
    // The reset button is active-low and asynchronous to clk. Using it
    // directly as a synchronous reset is good enough for now; module 4
    // explains the risk and how to fix it.
    assign rst = ~CPU_RESETN;

    // Blinky: bit 26 of a counter at 100 MHz toggles every 2^26 / 100e6 s.
    logic [26:0] free_count;
    counter #(.WIDTH(27)) u_free (.clk, .rst, .en(1'b1), .count(free_count));
    assign LED[0] = free_count[26];

    // 1 Hz clock enable.
    logic tick_1hz;
    strobe_gen #(.DIV(100_000_000)) u_1hz (.clk, .rst, .tick(tick_1hz));

    // Seconds counter: same counter module, slowed down by the enable.
    counter #(.WIDTH(8)) u_seconds (.clk, .rst, .en(tick_1hz), .count(LED[15:8]));

    // TODO(task 5): make LED[1] toggle once per second. You need one
    // flip-flop and tick_1hz. Notice you're not making a 1 Hz *clock*.
    assign LED[1] = 1'b0;          // placeholder: replace this line
    logic unused_tick;             // placeholder: delete once tick_1hz drives LED[1]
    assign unused_tick = tick_1hz;

    assign LED[7:2] = '0;

    logic unused_bits;
    assign unused_bits = &{1'b0, free_count[25:0]};
endmodule
