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
    always_comb begin
        y_and = a & b;
        y_or = a | b;
        y_xor = a ^ b;
        y_nand = ~(a & b);
        y_nor = ~(a | b);
        y_not_a = ~a;
    end
endmodule
