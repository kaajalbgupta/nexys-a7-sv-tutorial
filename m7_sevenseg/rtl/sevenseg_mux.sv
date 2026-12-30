// sevenseg_mux: 8-digit multiplexed 7-segment driver.
//   - value[3:0] is shown on digit 0 (rightmost), value[31:28] on digit 7
//   - blank[i] = 1 turns digit i off; dp[i] = 1 lights digit i's decimal point
//   - one digit is lit at a time, each for REFRESH_DIV clock cycles, in turn
//   - at most one anode is active at any time
//   - a digit must never show another digit's pattern, even for one cycle
// Build it from your earlier modules (seven_seg_decoder from m2 and
// strobe_gen from m3 are compiled in with it).
module sevenseg_mux #(
    parameter int REFRESH_DIV = 100_000   // 1 ms per digit at 100 MHz
) (
    input  logic        clk,
    input  logic        rst,
    input  logic [31:0] value,
    input  logic [7:0]  blank,
    input  logic [7:0]  dp,
    output logic [7:0]  an_n,    // anodes, active-low
    output logic [6:0]  seg_n,   // cathodes a..g, active-low (module 2 order)
    output logic        dp_n     // decimal point cathode, active-low
);
    // TODO(task 1): implement the display driver (spec in the header).
    // ---- placeholder: replace this block with your design ----
    assign an_n  = '1;
    assign seg_n = '1;
    assign dp_n  = 1'b1;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, clk, rst, value, blank, dp, REFRESH_DIV[0]};
    // ---- end placeholder ----
endmodule
