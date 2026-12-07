// adder: {cout, sum} = a + b + cin, for any WIDTH.
module adder #(
    parameter int WIDTH = 8
) (
    input  logic [WIDTH-1:0] a,
    input  logic [WIDTH-1:0] b,
    input  logic             cin,
    output logic [WIDTH-1:0] sum,
    output logic             cout
);
    // TODO(task 3): first a behavioural version (one line). Then, as a second
    // version, a structural one built from chained full adders.
    // Delete the placeholder block below.
    // ---- placeholder: replace this block with your design ----
    assign sum  = '0;
    assign cout = 1'b0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, a, b, cin};
    // ---- end placeholder ----
endmodule
