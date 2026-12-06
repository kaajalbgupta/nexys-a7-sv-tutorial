// Task 2: debouncer.
//
// A mechanical button "bounces": for a few milliseconds after it's pressed or
// released, the contact opens and closes rapidly. This module turns a bouncy
// (but already synchronized) input into a clean one:
//
//   q changes to the value of d only after d has held that new value for
//   STABLE_CYCLES consecutive clock cycles. Any shorter blip is ignored.
//
// On the board, STABLE_CYCLES = 1_000_000 (10 ms at 100 MHz). In the tests it's
// tiny so simulations stay fast.
module debounce #(
    parameter int STABLE_CYCLES = 1_000_000
) (
    input  logic clk,
    input  logic rst,   // q = 0 after reset
    input  logic d,     // synchronized, possibly bouncing
    output logic q      // clean
);
    // TODO(task 2): one counter and the output register.
    // Questions to answer before you write code:
    //   - When does the counter reset to zero?
    //   - What does the counter compare against, and what happens then?
    //   - How many bits does the counter need for STABLE_CYCLES?
    //   - Exactly how many cycles after d settles does q change? Write it down;
    //     your test will check it.

    // ---- placeholder: delete once you write the real logic ----
    assign q = 1'b0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, clk, rst, d, STABLE_CYCLES[0]};
endmodule
