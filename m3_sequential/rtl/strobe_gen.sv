// Task 4: a clock-enable ("strobe") generator.
//
// tick is high for exactly ONE clk cycle out of every DIV cycles. Logic that
// should run slower (once per second, once per pixel, once per UART bit) keeps
// using the fast clk, and only acts on cycles where tick is high:
//     if (tick) count <= count + 1;
// That's how you slow things down on an FPGA. Don't make a slower *clock* by
// dividing clk with a counter bit (module README explains why).
//
// After reset the first tick comes DIV cycles after rst is released (you
// choose: DIV or DIV-1? write down your choice and test it).
module strobe_gen #(
    parameter int DIV = 100_000_000   // 100 MHz / DIV = tick rate
) (
    input  logic clk,
    input  logic rst,
    output logic tick
);
    // TODO(task 4): a counter that counts to DIV-1 and restarts, with tick
    // asserted on one specific count.
    // - How many bits does the counter need? Look up $clog2.
    // - Is tick a register (assigned in always_ff) or combinational (assign
    //   from the count)? Either works; which one has a cleaner output?
    // - What should happen if DIV == 1?

    // ---- placeholder: delete once you write the real logic ----
    assign tick = 1'b0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, clk, rst, DIV[0]};
endmodule
