// Task 1: 8-digit multiplexed 7-segment driver.
//
// The Nexys A7's eight digits share ONE set of segment lines (CA..CG, DP).
// Each digit has its own anode enable (AN[7:0], active-low). To show eight
// different digits, light one digit at a time, cycling fast enough (~1 kHz
// per digit) that your eye sees all eight at once.
//
//   value[3:0] is shown on digit 0 (rightmost), value[31:28] on digit 7.
//   blank[i] = 1 turns digit i off entirely.
//   dp[i]    = 1 lights digit i's decimal point.
//   Each digit is lit for REFRESH_DIV clock cycles, then the next one.
//   Exactly one anode is active at a time (none if that digit is blanked).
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
    // TODO(task 1): build it from parts you already have:
    //   - strobe_gen (module 3) to advance to the next digit
    //   - a 3-bit digit index register
    //   - a mux picking the 4-bit nibble for the current digit
    //     (how do you write "nibble number idx" with an indexed part-select,
    //      value[idx*4 +: 4]?)
    //   - seven_seg_decoder (module 2)
    //   - one-hot, active-low anode decoding, respecting `blank`
    // Question: if the anode switches one cycle before the segments do, the
    // previous digit's pattern flashes on the new digit for a moment
    // ("ghosting"). How do you make sure they change on the same edge?

    // ---- placeholder: delete once you write the real logic ----
    assign an_n  = '1;
    assign seg_n = '1;
    assign dp_n  = 1'b1;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, clk, rst, value, blank, dp, REFRESH_DIV[0]};
endmodule
