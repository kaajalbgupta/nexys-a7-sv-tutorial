// Task 3: echo every received byte back to the sender.
//
//   rx -> uart_rx -> (byte) -> uart_tx -> tx
//
// last_byte holds the most recently received byte (for the LEDs).
module uart_echo #(
    parameter int CLKS_PER_BIT = 868
) (
    input  logic       clk,
    input  logic       rst,
    input  logic       rx,
    output logic       tx,
    output logic [7:0] last_byte
);
    // TODO(task 3): instantiate uart_rx and uart_tx and connect them.
    // Question: a byte arrives while the transmitter is still busy with the
    // previous one. Can that happen when both run at the same baud rate? What
    // happens to the byte if it does? (Stretch: add a small FIFO.)

    // ---- placeholder: delete once you write the real logic ----
    assign tx        = 1'b1;
    assign last_byte = '0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, clk, rst, rx, CLKS_PER_BIT[0]};
endmodule
