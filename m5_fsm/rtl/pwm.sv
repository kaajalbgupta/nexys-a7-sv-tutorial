// Task 3: pulse-width modulation, to dim the (very bright) RGB LEDs.
//
// out is 1 for `duty` cycles out of every 2**WIDTH cycles:
//   duty = 0           -> always 0
//   duty = 2**WIDTH-1  -> 1 for all but one cycle in each period
// At 100 MHz and WIDTH=8 the period is 2.56 us: far too fast to see flicker;
// your eye averages it into brightness.
module pwm #(
    parameter int WIDTH = 8
) (
    input  logic             clk,
    input  logic             rst,
    input  logic [WIDTH-1:0] duty,
    output logic             out
);
    // TODO(task 3): a free-running WIDTH-bit counter and one comparison.
    // Is `out` glitch-free if it's combinational from the counter? Does that
    // matter for an LED? (Would it matter if `out` drove a clock input?)

    // ---- placeholder: delete once you write the real logic ----
    assign out = 1'b0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, clk, rst, duty};
endmodule
