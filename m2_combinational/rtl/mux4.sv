// Task 2b: a 4:1 multiplexer using `case` inside `always_comb`.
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
    always_comb begin
        // TODO(task 2b): a `case (sel)` with one branch per input.
        // Question: sel is 2 bits, so there are exactly 4 cases. Does your
        // case still need a `default`? What does lint say either way? (Task 5
        // explains why this matters.)

        // ---- placeholder: delete once you write the real logic ----
        y = '0;
    end

    // ---- placeholder: delete once you use the inputs ----
    logic unused_inputs;
    assign unused_inputs = &{1'b0, sel, d0, d1, d2, d3};
endmodule
