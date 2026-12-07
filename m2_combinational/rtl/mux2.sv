// mux2: y = d0 when sel == 0, d1 when sel == 1. Write it with the ?: operator.
module mux2 #(
    parameter int WIDTH = 8
) (
    input  logic             sel,
    input  logic [WIDTH-1:0] d0,
    input  logic [WIDTH-1:0] d1,
    output logic [WIDTH-1:0] y
);
    // TODO(task 2): drive y with the ?: operator. Delete the placeholder block below.
    // ---- placeholder: replace this block with your design ----
    assign y = '0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, sel, d0, d1};
    // ---- end placeholder ----
endmodule
