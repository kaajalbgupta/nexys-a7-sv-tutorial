// traffic_light: controller for a crossroads with a north-south (ns) and an
// east-west (ew) light. Colours are {r,g,b}:
//     RED = 3'b100   YELLOW = 3'b110   GREEN = 3'b010
//
// Sequence (durations in ticks; time only passes on cycles where tick = 1):
//   NS green,  EW red     GREEN_TICKS     <- state after reset
//   NS yellow, EW red     YELLOW_TICKS
//   both red              ALL_RED_TICKS
//   NS red,    EW green   GREEN_TICKS
//   NS red,    EW yellow  YELLOW_TICKS
//   both red              ALL_RED_TICKS
//   ... repeat.
//
// ns_rgb and ew_rgb are Moore outputs. walk is a Mealy output: 1 while both
// lights are red AND ped = 1.
module traffic_light #(
    parameter int GREEN_TICKS   = 5,
    parameter int YELLOW_TICKS  = 2,
    parameter int ALL_RED_TICKS = 1
) (
    input  logic       clk,
    input  logic       rst,
    input  logic       tick,     // 1-cycle clock enable
    input  logic       ped,      // pedestrian button level (debounced)
    output logic [2:0] ns_rgb,
    output logic [2:0] ew_rgb,
    output logic       walk
);
    // TODO(tasks 1 and 2)
    // ---- placeholder: replace this block with your design ----
    assign ns_rgb = 3'b000;
    assign ew_rgb = 3'b000;
    assign walk   = 1'b0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, clk, rst, tick, ped,
                             GREEN_TICKS[0], YELLOW_TICKS[0], ALL_RED_TICKS[0]};
    // ---- end placeholder ----
endmodule
