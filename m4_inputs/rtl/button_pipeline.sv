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
    logic btn_sync;
    sync2 u_sync2(.clk, .d(btn_async), .q(btn_sync));
    logic debounced_btn_sync;
    debounce #(.STABLE_CYCLES(STABLE_CYCLES)) u_debounce(.clk, .rst, .d(btn_sync), .q(debounced_btn_sync));
    assign level = bypass ? btn_sync : debounced_btn_sync;
    rise_detect u_rise_detect(.clk, .rst, .d(level), .pulse(press));
endmodule
