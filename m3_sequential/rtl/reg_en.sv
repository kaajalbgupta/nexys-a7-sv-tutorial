// reg_en: a WIDTH-bit register with synchronous reset and enable.
// On every rising edge of clk:
//   rst = 1         -> q becomes 0
//   else en = 1     -> q becomes d
//   else            -> q keeps its value
module reg_en #(
    parameter int WIDTH = 8
) (
    input  logic             clk,
    input  logic             rst,
    input  logic             en,
    input  logic [WIDTH-1:0] d,
    output logic [WIDTH-1:0] q
);
    always_ff @(posedge clk) begin 
        if (rst == 1'b1) q <= '0;
        else if (en == 1'b1) q <= d;
    end
endmodule
