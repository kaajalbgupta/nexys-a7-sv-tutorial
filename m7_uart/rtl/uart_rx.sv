// Task 2: UART receiver, 8N1.
//
// rx is asynchronous: it comes from another chip with its own clock. So:
//   1. synchronize it (sync2 from module 4)
//   2. wait for a falling edge (the start bit)
//   3. wait half a bit, check the line is still 0 (otherwise it was a glitch)
//   4. then sample every CLKS_PER_BIT cycles: 8 data bits (LSB first), then
//      the stop bit, each sampled in the MIDDLE of its bit period
//   5. pulse `valid` for one cycle with the byte in `data`; if the stop bit
//      read 0, also pulse `frame_err` (and still drop back to idle)
module uart_rx #(
    parameter int CLKS_PER_BIT = 868
) (
    input  logic       clk,
    input  logic       rst,
    input  logic       rx,         // asynchronous serial line, idle high
    output logic [7:0] data,       // valid when `valid` is 1
    output logic       valid,      // one-cycle pulse per received byte
    output logic       frame_err   // one-cycle pulse: stop bit was 0
);
    // TODO(task 2): synchronizer, FSM, baud counter, bit index, shift register.
    // Questions:
    //   - Why sample in the middle of the bit, not at the start?
    //   - The PC's baud clock isn't exactly yours. Over 10 bits, how far can
    //     the two clocks disagree before the last sample lands in the wrong
    //     bit? (Your test will try a 2% error.)
    //   - When should the receiver be ready to see the next start bit?

    // ---- placeholder: delete once you write the real logic ----
    assign data      = '0;
    assign valid     = 1'b0;
    assign frame_err = 1'b0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, clk, rst, rx, CLKS_PER_BIT[0]};
endmodule
