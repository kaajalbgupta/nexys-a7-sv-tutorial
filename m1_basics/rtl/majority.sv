// Task 4: 3-input majority vote.
//
// y is 1 when at least two of the three inputs are 1. This is your first
// "design from a specification": write the truth table, find a Boolean
// expression, then write it in SystemVerilog.
module majority (
    input  logic a,
    input  logic b,
    input  logic c,
    output logic y
);
    // TODO(task 4): write y as a sum of products (ANDs ORed together).
    // Hint: how many rows of the 8-row truth table have y = 1? Can some of
    // those rows be merged into a shorter product term?

    // ---- placeholder: delete once you write the real logic ----
    assign y = 1'b0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, a, b, c};
endmodule
