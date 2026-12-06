// Task 3: rising-edge detector.
//
// pulse is 1 for exactly one clock cycle each time d goes from 0 to 1.
// "Increment a counter when the button is pressed" means "increment when
// pulse is 1", not "while the button is held".
module rise_detect (
    input  logic clk,
    input  logic rst,
    input  logic d,
    output logic pulse
);
    // TODO(task 3): remember last cycle's d in a register, and compare.
    // Is pulse combinational (from d and the register) or registered? What
    // does each choice do to the timing of pulse relative to d?

    // ---- placeholder: delete once you write the real logic ----
    assign pulse = 1'b0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, clk, rst, d};
endmodule
