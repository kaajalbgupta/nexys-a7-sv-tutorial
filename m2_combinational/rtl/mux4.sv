// mux4: y = d<sel>. Write it with a case statement in always_comb.
module mux4 #(
    parameter int WIDTH = 8
) (
    input  logic [1:0]       sel,
    input  logic [WIDTH-1:0] d0,
    input  logic [WIDTH-1:0] d1,
    input  logic [WIDTH-1:0] d2,
    input  logic [WIDTH-1:0] d3,
    output logic [WIDTH-1:0] y
);
    // TODO(task 2): an always_comb block with a case on sel that covers
    // every value of sel. Delete the placeholder block below.
    // ---- placeholder: replace this block with your design ----
    assign y = '0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, sel, d0, d1, d2, d3};
    // ---- end placeholder ----
endmodule
