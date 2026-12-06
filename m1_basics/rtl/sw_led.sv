// sw_led: each LED shows the state of the switch with the same index.
module sw_led (
    input  logic [7:0] sw,
    output logic [7:0] led
);
    // ---- placeholder: replace this block with your design ----
    assign led = '0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, sw};
    // ---- end placeholder ----
endmodule
