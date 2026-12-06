// Task 3: the same gates, written inside an `always_comb` block.
//
// Same ports and same behaviour as gates.sv, so the same test runs against
// both. always_comb is how you'll write most combinational logic once it needs
// if/case statements; here you see it in the simplest possible setting.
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
        // TODO(task 3): assign every output with blocking assignments (=).
        // Question: what would happen if you forgot to assign one of them here?
        // (Module 2 answers this properly.)

        // ---- placeholder: delete once you write the real logic ----
        y_and   = 1'b0;
        y_or    = 1'b0;
        y_xor   = 1'b0;
        y_nand  = 1'b0;
        y_nor   = 1'b0;
        y_not_a = 1'b0;
    end

    // ---- placeholder: delete once you use a and b ----
    logic unused_inputs;
    assign unused_inputs = &{1'b0, a, b};
endmodule
