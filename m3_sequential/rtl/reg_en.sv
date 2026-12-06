// Task 1: a register with synchronous reset and enable.
//
// On every rising edge of clk:
//   rst = 1           -> q becomes 0
//   else if en = 1    -> q becomes d
//   else              -> q keeps its value
// This is the most important building block in the whole tutorial: every
// counter, shift register and state machine is this plus some logic on d.
module reg_en #(
    parameter int WIDTH = 8
) (
    input  logic             clk,
    input  logic             rst,
    input  logic             en,
    input  logic [WIDTH-1:0] d,
    output logic [WIDTH-1:0] q
);
    // TODO(task 1): one always_ff block, triggered on the rising edge of clk,
    // using nonblocking assignments (<=).
    // Questions: why does "keeps its value" need no code at all here, when in
    // always_comb (module 2) it created a latch? And why is rst checked first?

    // ---- placeholder: delete once you write the real logic ----
    assign q = '0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, clk, rst, en, d};
endmodule
