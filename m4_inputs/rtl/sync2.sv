// sync2: two-flop synchronizer. d is asynchronous to clk; q is d
// synchronized to clk, two clock cycles later.
module sync2 #(
    parameter int WIDTH = 1
) (
    input  logic             clk,
    input  logic [WIDTH-1:0] d,   // asynchronous input
    output logic [WIDTH-1:0] q    // synchronized to clk
);
    // TODO(task 1)
    // ---- placeholder: replace this block with your design ----
    assign q = '0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, clk, d};
    // ---- end placeholder ----
endmodule
