// sw_led: each LED shows the state of the switch with the same index.
module sw_led (
    input  logic [7:0] sw,
    output logic [7:0] led
);
    // TODO(task 1): drive led from sw, using a continuous assignment.
    // Delete the placeholder block below once your code drives every output.
    // ---- placeholder: replace this block with your design ----
    assign led = '0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, sw};
    // ---- end placeholder ----
endmodule
