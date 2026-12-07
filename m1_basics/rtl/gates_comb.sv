// gates_comb: same ports and behaviour as gates.sv, written inside an
// always_comb block instead of with continuous assignments.
module gates_comb (
    input  logic a,
    input  logic b,
    output logic y_and,
    output logic y_or,
    output logic y_xor,
    output logic y_nand,
    output logic y_nor,
    output logic y_not_a
);
    // TODO(task 3): one always_comb block that assigns all six outputs.
    // Delete the placeholder block below once your code drives every output.
    // ---- placeholder: replace this block with your design ----
    assign {y_and, y_or, y_xor, y_nand, y_nor, y_not_a} = '0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, a, b};
    // ---- end placeholder ----
endmodule
