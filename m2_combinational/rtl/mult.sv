// mult: unsigned multiplier. y = a * b, for any WIDTH.
module mult #(
    parameter int WIDTH = 8
) (
    input  logic [WIDTH-1:0]   a,
    input  logic [WIDTH-1:0]   b,
    output logic [2*WIDTH-1:0] y
);
    assign y = a * b;
endmodule
