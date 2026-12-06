// Task 1: two-flop synchronizer.
//
// `d` comes from outside the clock domain (a button, a UART line from another
// chip): it can change at any instant, including right at a clock edge. The
// first flip-flop may go metastable; the second gives it a full clock period to
// settle before anything else looks at the value. q is d delayed by 2 cycles.
//
// Rules: no logic between the two flops, and nothing else may read the first
// flop's output. (Why?)
module sync2 #(
    parameter int WIDTH = 1
) (
    input  logic             clk,
    input  logic [WIDTH-1:0] d,   // asynchronous input
    output logic [WIDTH-1:0] q    // synchronized to clk
);
    // TODO(task 1): two registers in series. No reset needed: why is that OK
    // here? (What would the output be a few cycles after power-up anyway?)
    // Optional: Vivado recognizes synchronizers better if you mark the flops
    // with (* ASYNC_REG = "TRUE" *). Look it up in the FPGA Programming
    // Handbook or Xilinx UG901 and decide whether to use it.

    // ---- placeholder: delete once you write the real logic ----
    assign q = '0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, clk, d};
endmodule
