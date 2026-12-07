// sw_led: each LED shows the state of the switch with the same index.
module sw_led (
    input  logic [7:0] sw,
    output logic [7:0] led
);
    assign led = sw;
endmodule
