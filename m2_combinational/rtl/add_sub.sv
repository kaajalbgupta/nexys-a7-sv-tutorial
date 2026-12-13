// add_sub: SIGNED (two's complement) adder or subtractor.
//   SELECTOR = "ADD": y = a + b
//   SELECTOR = "SUB": y = a - b
// a and b are WIDTH-bit two's complement numbers. y is 2*WIDTH bits, so the
// board can show it on all 16 LEDs: -1 lights every LED.
module add_sub #(
    parameter int    WIDTH    = 8,
    parameter string SELECTOR = "ADD"
) (
    input  logic signed [WIDTH-1:0]   a,
    input  logic signed [WIDTH-1:0]   b,
    output logic signed [2*WIDTH-1:0] y
);
    if (SELECTOR == "ADD")
        assign y = a + b;
    else if (SELECTOR == "SUB") 
        assign y = a - b;
    else begin : g_bad_selector
        $error("add_sub: unknown SELECTOR \"%s\"", SELECTOR);
    end
endmodule
