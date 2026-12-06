// Task 4: compose the three blocks above into one reusable input stage.
//
//   btn_async -> sync2 -> debounce -> rise_detect -> press
//                                  \-> level
//
// With bypass = 1 the debouncer is skipped (synchronized signal goes straight
// to the edge detector and to level), so on the board you can *see* what
// bouncing does to a counter.
module button_pipeline #(
    parameter int STABLE_CYCLES = 1_000_000
) (
    input  logic clk,
    input  logic rst,
    input  logic btn_async,  // straight from the pin
    input  logic bypass,     // 1 = skip the debouncer
    output logic level,      // clean (or, in bypass, raw synchronized) level
    output logic press       // one-cycle pulse per press
);
    // TODO(task 4): declare the internal signals, instantiate sync2, debounce
    // and rise_detect (pass STABLE_CYCLES down), and add the bypass mux.
    // Should bypass itself be synchronized? It comes from a switch...

    // ---- placeholder: delete once you write the real logic ----
    assign level = 1'b0;
    assign press = 1'b0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, clk, rst, btn_async, bypass, STABLE_CYCLES[0]};
endmodule
