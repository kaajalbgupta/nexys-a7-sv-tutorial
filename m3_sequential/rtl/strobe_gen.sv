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
    // ---- placeholder: replace this block with your design ----
    assign tick = 1'b0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, clk, rst, DIV[0]};
    // ---- end placeholder ----
endmodule
