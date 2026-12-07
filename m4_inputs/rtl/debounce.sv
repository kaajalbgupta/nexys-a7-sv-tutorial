// debounce: q follows d, but only changes to d's value after d has held
// that new value for STABLE_CYCLES consecutive clock cycles. Shorter blips
// are ignored. d is already synchronized. q = 0 after reset.
// Board: STABLE_CYCLES = 1_000_000 (10 ms). Tests: 16.
module debounce #(
    parameter int STABLE_CYCLES = 1_000_000
) (
    input  logic clk,
    input  logic rst,
    input  logic d,
    output logic q
);
    // TODO(task 2)
    // ---- placeholder: replace this block with your design ----
    assign q = 1'b0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, clk, rst, d, STABLE_CYCLES[0]};
    // ---- end placeholder ----
endmodule
