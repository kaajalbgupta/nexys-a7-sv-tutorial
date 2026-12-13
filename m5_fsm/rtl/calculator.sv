// calculator: a pocket-calculator state machine.
// (The FPGA Programming Handbook, chapter 5, project 4.)
//
// You type "A + B - C =" as: set the switches to A, press +, set them to B,
// press -, set them to C, press =. The result appears in accum.
//
// Registers: accum (32 bits) and pending (a calc_pkg::op_t). After reset,
// accum = 0, pending = OP_NONE and busy = 0.
//
// Inputs op_add .. op_eq are 1-cycle press pulses, at most one per cycle.
// On the clock edge that sees a press:
//   op (+ - * /), pending == OP_NONE:  accum <= sw;              pending <= op
//   op (+ - * /), pending == P:        accum <= accum P sw;      pending <= op
//   =,            pending == P:        accum <= accum P sw;      pending <= OP_NONE
//   =,            pending == OP_NONE:  nothing changes
// "accum P sw" for + - * is calc_pkg::apply_op. For / it is accum / sw
// through a divider_nr (BITS = 32, divisor = sw zero-extended):
//   - busy is 1 from the cycle after the press until the cycle in which
//     accum holds the quotient (and pending holds the new op)
//   - presses while busy are ignored, and the switches may change while busy
//   - dividing by 0 gives an unspecified accum, but busy must still end
module calculator (
    input  logic        clk,
    input  logic        rst,
    input  logic [15:0] sw,
    input  logic        op_add,
    input  logic        op_sub,
    input  logic        op_mult,
    input  logic        op_div,
    input  logic        op_eq,
    output logic [31:0] accum,
    output logic        busy
);
    import calc_pkg::*;

    // TODO(task 7)
    // ---- placeholder: replace this block with your design ----
    assign accum = '0;
    assign busy  = 1'b0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, clk, rst, sw, op_add, op_sub, op_mult, op_div, op_eq};
    // ---- end placeholder ----
endmodule
