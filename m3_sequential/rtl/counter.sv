// counter: up-counter with synchronous reset and count enable.
//   rst = 1 -> count = 0
//   en  = 1 -> count = count + 1, wrapping from 2**WIDTH-1 to 0
//   else    -> count holds
module counter #(
    parameter int WIDTH = 8
) (
    input  logic             clk,
    input  logic             rst,
    input  logic             en,
    output logic [WIDTH-1:0] count
);
    always_ff @(posedge clk) begin 
        if (rst) count <= '0;
        else if (en) count <= count + 1;
    end
endmodule
