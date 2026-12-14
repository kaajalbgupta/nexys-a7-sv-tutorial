// sync2: two-flop synchronizer. d is asynchronous to clk; q is d
// synchronized to clk, two clock cycles later.
module sync2 #(
    parameter int WIDTH = 1
) (
    input  logic             clk,
    input  logic [WIDTH-1:0] d,   // asynchronous input
    output logic [WIDTH-1:0] q    // synchronized to clk
);
    logic[WIDTH-1:0] sync;
    always_ff @(posedge clk) begin 
        sync <= d;
        q <= sync;
    end
endmodule
