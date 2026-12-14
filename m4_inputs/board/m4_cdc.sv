// Board top for task 7: a press counter in one clock domain, shown on the
// LEDs from another.  make bit M=m4 B=cdc
//
//   clk_a (100 MHz, from the MMCM): BTNC -> button_pipeline -> 16-bit counter
//   clk_b ( 65 MHz, from the MMCM): the count, carried across two ways:
//       gray_cdc      -> LED[15:0] when SW15 = 0
//       handshake_cdc -> LED[15:0] when SW15 = 1
//   SW0 = 1  "turbo": the counter counts every clk_a cycle (100 million a
//            second) instead of once per press, to give the crossings a
//            workout. The LEDs blur; watch the red LEDs instead.
//   LED16 red: lights (and stays lit) if the Gray-code output ever went
//              backwards. LED17 red: the same for the handshake output.
//              A counter only goes up, so either one lighting means a
//              crossing delivered a value the counter never had.
//   CPU_RESETN clears everything, including the red LEDs.
module m4_cdc (
    input  logic        CLK100MHZ,
    input  logic        CPU_RESETN,
    input  logic        BTNC,
    input  logic [15:0] SW,
    output logic [15:0] LED,
    output logic        LED16_R,
    output logic        LED17_R
);
    // ---- clocks: both from one MMCM (board/clk_wiz_m4.tcl) ----
    logic clk_a, clk_b, locked;
`ifdef VERILATOR
    // The MMCM only exists in Vivado; for lint, pretend.
    assign clk_a  = CLK100MHZ;
    assign clk_b  = CLK100MHZ;
    assign locked = 1'b1;
`else
    clk_wiz_m4 u_clk (.clk_in1(CLK100MHZ), .clk_out1(clk_a), .clk_out2(clk_b), .locked);
`endif

    // ---- resets: one per clock domain ----
    // Hold both domains in reset until the MMCM has locked, and while
    // CPU_RESETN is pressed.
    logic rst_any, rst_a, rst_b;
    assign rst_any = ~CPU_RESETN | ~locked;
    // TODO(task 7): rst_any is asynchronous to both clocks. Give each domain
    // its own properly synchronized reset, as in task 5.
    // ---- placeholder: replace this block ----
    assign rst_a = rst_any;
    assign rst_b = rst_any;
    // ---- end placeholder ----

    // ---- clk_a domain: count presses (or every cycle, in turbo) ----
    logic press, level;
    logic [15:0] count_a;
    button_pipeline #(.STABLE_CYCLES(1_000_000)) u_btn (
        .clk(clk_a), .rst(rst_a), .btn_async(BTNC), .bypass(1'b0), .level, .press
    );
    counter #(.WIDTH(16)) u_count (.clk(clk_a), .rst(rst_a), .en(press | SW[0]), .count(count_a));

    // ---- the crossings ----
    logic [15:0] gray_b, hs_b;
    gray_cdc #(.WIDTH(16)) u_gray (
        .src_clk(clk_a), .src_rst(rst_a), .src_data(count_a),
        .dst_clk(clk_b), .dst_rst(rst_b), .dst_data(gray_b)
    );
    handshake_cdc #(.WIDTH(16)) u_hs (
        .src_clk(clk_a), .src_rst(rst_a), .src_data(count_a),
        .dst_clk(clk_b), .dst_rst(rst_b), .dst_data(hs_b)
    );

    // ---- clk_b domain: display, and check the outputs never go backwards ----
    // SW15 comes straight from a pin; a glitch while flipping it only
    // changes which value is shown for one cycle, so it isn't synchronized.
    always_ff @(posedge clk_b) LED <= SW[15] ? hs_b : gray_b;

    logic [15:0] gray_prev, hs_prev;
    logic        gray_bad, hs_bad;
    always_ff @(posedge clk_b) begin
        gray_prev <= gray_b;
        hs_prev   <= hs_b;
        if (rst_b) begin
            gray_bad <= 1'b0;
            hs_bad   <= 1'b0;
        end else begin
            // "went backwards" = the step, mod 2**16, is more than half way round
            if (16'(gray_b - gray_prev) >= 16'h8000) gray_bad <= 1'b1;
            if (16'(hs_b - hs_prev)     >= 16'h8000) hs_bad   <= 1'b1;
        end
    end
    assign LED16_R = gray_bad;
    assign LED17_R = hs_bad;

    logic unused;
    assign unused = &{1'b0, level, SW[14:1]};
endmodule
