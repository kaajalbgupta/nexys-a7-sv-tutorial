// Task 3: a parameterized ripple-carry adder: {cout, sum} = a + b + cin.
module adder #(
    parameter int WIDTH = 8
) (
    input  logic [WIDTH-1:0] a,
    input  logic [WIDTH-1:0] b,
    input  logic             cin,
    output logic [WIDTH-1:0] sum,
    output logic             cout
);
    // TODO(task 3): two ways, try both (keep the one you prefer):
    //   (a) behavioural: one assign using + and a concatenation on the left.
    //       How wide must the left-hand side be to keep the carry?
    //   (b) structural: a 1-bit full adder written as Boolean equations, and a
    //       `for` loop (or `generate`) that chains WIDTH of them.
    // Then build both and compare utilization.rpt after `make bit M=m2`.
    // Does Vivado produce the same hardware?

    // ---- placeholder: delete once you write the real logic ----
    assign sum  = '0;
    assign cout = 1'b0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, a, b, cin};
endmodule
