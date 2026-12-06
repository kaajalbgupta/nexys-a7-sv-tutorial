// Task 1: switches to LEDs.
//
// The smallest useful module: eight inputs, eight outputs, and a wire between
// each pair. When this works on the board, flipping switch i lights LED i.
module sw_led (
    input  logic [7:0] sw,
    output logic [7:0] led
);
    // TODO(task 1): drive `led` from `sw` with one continuous assignment.
    // Hint: what does `assign` do, and how wide are both sides?

    // ---- placeholder: delete everything below once you write the real logic ----
    assign led = '0;
    logic unused_inputs;                 // lint ignores signals named unused*
    assign unused_inputs = &{1'b0, sw};  // so -Wall doesn't complain sw is unused
endmodule
