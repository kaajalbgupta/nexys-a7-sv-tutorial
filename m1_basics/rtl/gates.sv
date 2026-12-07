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
    assign y_and = a && b;
    assign y_or = a || b;
    assign y_xor = a ^ b;
    assign y_nand = ~(a && b);
    assign y_nor = ~(a || b);
    assign y_not_a = ~a;
endmodule
