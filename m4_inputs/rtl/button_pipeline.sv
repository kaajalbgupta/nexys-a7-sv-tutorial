// button_pipeline: a reusable button input stage.
//
//   btn_async -> sync2 -> debounce -> rise_detect -> press
//                                  \-> level
//
// bypass = 1 skips the debouncer (the synchronized signal feeds level and
// the edge detector directly), to show what bouncing does.
module button_pipeline #(
    parameter int STABLE_CYCLES = 1_000_000
) (
    input  logic clk,
    input  logic rst,
    input  logic btn_async,  // straight from the pin
    input  logic bypass,     // 1 = skip the debouncer
    output logic level,      // clean (or, in bypass, synchronized) level
    output logic press       // one-cycle pulse per press
);
    // TODO(task 4): instantiate your sync2, debounce and rise_detect.
    // ---- placeholder: replace this block with your design ----
    assign level = 1'b0;
    assign press = 1'b0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, clk, rst, btn_async, bypass, STABLE_CYCLES[0]};
    // ---- end placeholder ----
endmodule
