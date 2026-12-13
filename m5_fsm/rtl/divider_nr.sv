// divider_nr: unsigned non-restoring divider, one quotient bit per step.
// (The FPGA Programming Handbook, chapter 5, figure 5.13.)
//
//   quotient = dividend / divisor, remainder = dividend % divisor
//
// Handshake:
//   - start is a 1-cycle pulse, given only while the divider is idle
//   - dividend and divisor are held steady from start until done
//   - done is a 1-cycle pulse; quotient and remainder are valid in that
//     cycle and keep their values until the next start
//   - done comes at most 4*BITS + 4 cycles after start
//   - divisor = 0: quotient and remainder can be anything, but done must
//     still come
//
// The intermediate remainder needs one bit more than BITS: why?
module divider_nr #(
    parameter int BITS = 16
) (
    input  logic            clk,
    input  logic            rst,
    input  logic            start,
    input  logic [BITS-1:0] dividend,
    input  logic [BITS-1:0] divisor,
    output logic            done,
    output logic [BITS-1:0] quotient,
    output logic [BITS-1:0] remainder
);
    // TODO(task 6)
    // ---- placeholder: replace this block with your design ----
    assign done      = 1'b0;
    assign quotient  = '0;
    assign remainder = '0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, clk, rst, start, dividend, divisor};
    // ---- end placeholder ----
endmodule
