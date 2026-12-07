// gates: six basic gates of inputs a and b, written with continuous assignments.
//   y_and = a AND b     y_or  = a OR b     y_xor   = a XOR b
//   y_nand = NOT(a AND b)   y_nor = NOT(a OR b)   y_not_a = NOT a
module gates (
    input  logic a,
    input  logic b,
    output logic y_and,
    output logic y_or,
    output logic y_xor,
    output logic y_nand,
    output logic y_nor,
    output logic y_not_a
);
    // TODO(task 2): one continuous assignment per output, six in all.
    // Delete the placeholder block below once your code drives every output.
    // ---- placeholder: replace this block with your design ----
    assign {y_and, y_or, y_xor, y_nand, y_nor, y_not_a} = '0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, a, b};
    // ---- end placeholder ----
endmodule
