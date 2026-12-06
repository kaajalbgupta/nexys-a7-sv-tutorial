// Board wrapper for module 7: UART echo at 115200 baud.
// The FT2232's second channel is a USB-UART bridge. Signal names are from the
// FPGA's point of view in Digilent's XDC:
//   UART_TXD_IN  = data *into* the FPGA (the PC transmits)
//   UART_RXD_OUT = data *out of* the FPGA (the PC receives)
// LED[7:0] shows the last received byte. Run `make term` and type.
module m7_top (
    input  logic       CLK100MHZ,
    input  logic       CPU_RESETN,
    input  logic       UART_TXD_IN,
    output logic       UART_RXD_OUT,
    output logic [7:0] LED
);
    logic clk, rst;
    assign clk = CLK100MHZ;
    assign rst = ~CPU_RESETN;   // replace with your module-4 reset synchronizer

    uart_echo #(.CLKS_PER_BIT(868)) u_echo (
        .clk, .rst, .rx(UART_TXD_IN), .tx(UART_RXD_OUT), .last_byte(LED)
    );
endmodule
