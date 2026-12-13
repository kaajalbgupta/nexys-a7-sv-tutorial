// strobe_gen: clock-enable generator.
// tick is 1 for exactly one clk cycle out of every DIV cycles (DIV >= 1).
// When the first tick comes after reset is up to you: document your choice.
module strobe_gen #(
    parameter int DIV = 100_000_000   // 100 MHz / DIV = tick rate
) (
    input  logic clk,
    input  logic rst,
    output logic tick
);
    logic[32:0] counter;
    always @(posedge clk) begin 
        if (rst) begin 
            counter <= '0; 
            tick <= '0; 
        end
        else begin 
            if (counter == DIV - 1) counter <= '0;
            else counter <= counter + 1;
            tick <= (counter == DIV - 1);
        end
    end
endmodule
