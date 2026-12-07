// majority: y = 1 when at least two of a, b, c are 1.
module majority (
    input  logic a,
    input  logic b,
    input  logic c,
    output logic y
);
    // TODO(task 4): write the truth table on paper first, then turn it
    // into a logic expression for y. Delete the placeholder block below.
    // ---- placeholder: replace this block with your design ----
    assign y = 1'b0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, a, b, c};
    // ---- end placeholder ----
endmodule
