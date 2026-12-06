// Task 2: basic gates using continuous assignments (`assign`).
module gates (
    input  logic a,
    input  logic b,
    output logic y_and,
    output logic y_or,
    output logic y_xor,
    output logic y_nand,
    output logic y_nor,
    output logic y_not_a   // NOT a (b is not involved)
);
    // TODO(task 2): one `assign` per output, using the bitwise operators
    // & | ^ ~ . (Which two outputs are just negations of other outputs?)

    // ---- placeholder: delete once you write the real logic ----
    assign y_and   = 1'b0;
    assign y_or    = 1'b0;
    assign y_xor   = 1'b0;
    assign y_nand  = 1'b0;
    assign y_nor   = 1'b0;
    assign y_not_a = 1'b0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, a, b};
endmodule
