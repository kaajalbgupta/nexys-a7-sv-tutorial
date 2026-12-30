// pwm: out is 1 for `duty` clock cycles out of every 2**WIDTH cycles.
module pwm #(
    parameter int WIDTH = 8
) (
    input  logic             clk,
    input  logic             rst,
    input  logic [WIDTH-1:0] duty,
    output logic             out
);
   logic[WIDTH:0] duty_cycles_finished;

   always_ff @(posedge clk) begin
    if (rst | duty_cycles_finished >= 2 << (WIDTH - 1)) duty_cycles_finished <= 1;
    else duty_cycles_finished <= duty_cycles_finished + 1;
   end

   assign out = (duty_cycles_finished <= duty);
endmodule
