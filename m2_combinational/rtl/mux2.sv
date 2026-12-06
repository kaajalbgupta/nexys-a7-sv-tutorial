// Task 2a: a 2:1 multiplexer, WIDTH bits wide, using the ?: operator.
// y = d0 when sel == 0, d1 when sel == 1.
module mux2 #(
    parameter int WIDTH = 8
) (
    input  logic             sel,
    input  logic [WIDTH-1:0] d0,
    input  logic [WIDTH-1:0] d1,
    output logic [WIDTH-1:0] y
);
    // TODO(task 2a): one line with the conditional operator.

    // ---- placeholder: delete once you write the real logic ----
    assign y = '0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, sel, d0, d1};
endmodule
