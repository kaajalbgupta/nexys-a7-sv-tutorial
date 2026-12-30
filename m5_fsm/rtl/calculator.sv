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
    op_t pending;
    logic division_done;
    logic [31:0] unused_remainder;
    logic [31:0] quotient;
    logic start_division;
    logic[31:0] divisor;
    divider_nr #(.BITS(32)) u_divider(.clk, .rst, 
                .start(start_division), .dividend(accum), .divisor, 
                .done(division_done), .quotient, 
                .remainder(unused_remainder));

    always_ff @(posedge clk) begin
        if (rst) begin 
            accum <= '0;
            busy <= '0;
            pending <= OP_NONE;
            start_division <= '0;
        end else if (busy) begin 
            start_division <= 0;
            if (division_done) begin 
                busy <= '0;
                accum <= quotient;
            end
        end else begin 
            if (op_eq | op_add | op_sub | op_mult | op_div) begin
                if (!op_eq & pending == OP_NONE) accum <= sw;
                else begin 
                    accum <= apply_op(pending, accum, sw);
                    divisor <= sw;
                    if (pending == OP_DIV) begin 
                        busy <= 1;
                        start_division <= 1;
                    end
                end
            end

            priority case (1'b1)
                op_eq: pending <= OP_NONE;
                op_add: pending <= OP_ADD;
                op_sub: pending <= OP_SUB;
                op_mult: pending <= OP_MULT;
                op_div:  pending <= OP_DIV;
                default: pending <= pending;
            endcase
        end
    end
endmodule
