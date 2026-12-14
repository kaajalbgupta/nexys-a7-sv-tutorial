// rise_detect: pulse is 1 for exactly one clock cycle each time d goes
// from 0 to 1. d is synchronous to clk.
module rise_detect (
    input  logic clk,
    input  logic rst,
    input  logic d,
    output logic pulse
);
    logic prev_d;
    always_ff @(posedge clk) begin 
        prev_d <= d;
        pulse <= (rst == '0 && prev_d == '0 & d == 1'b1);
    end
endmodule
