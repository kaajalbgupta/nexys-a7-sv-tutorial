// rise_detect: pulse is 1 for exactly one clock cycle each time d goes
// from 0 to 1.
module rise_detect (
    input  logic clk,
    input  logic rst,
    input  logic d,
    output logic pulse
);
    // ---- placeholder: replace this block with your design ----
    assign pulse = 1'b0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, clk, rst, d};
    // ---- end placeholder ----
endmodule
