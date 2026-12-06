// Tasks 1-2: a traffic-light controller for a crossroads.
//
// Two lights: north-south (ns) and east-west (ew), each an RGB value {r,g,b}:
//     RED = 3'b100   YELLOW = 3'b110 (red + green)   GREEN = 3'b010
//
// Sequence (durations are counted in `tick`s, a clock enable):
//   NS green, EW red      for GREEN_TICKS     <- state after reset
//   NS yellow, EW red     for YELLOW_TICKS
//   both red              for ALL_RED_TICKS
//   NS red, EW green      for GREEN_TICKS
//   NS red, EW yellow     for YELLOW_TICKS
//   both red              for ALL_RED_TICKS
//   ... and back to the start.
//
// `walk` (task 2, Mealy output): 1 while both lights are red AND the
// pedestrian button is currently held (ped = 1). It depends on the state AND
// directly on an input, which is what makes it Mealy.
module traffic_light #(
    parameter int GREEN_TICKS   = 5,
    parameter int YELLOW_TICKS  = 2,
    parameter int ALL_RED_TICKS = 1
) (
    input  logic       clk,
    input  logic       rst,
    input  logic       tick,     // 1-cycle clock enable: time passes only when tick=1
    input  logic       ped,      // pedestrian button level (debounced)
    output logic [2:0] ns_rgb,
    output logic [2:0] ew_rgb,
    output logic       walk
);
    // TODO(task 1): the FSM, in three parts.
    //   (a) typedef enum logic [N:0] { ... } state_t;  List your states. How
    //       many are there? (Are the two "both red" phases one state or two?
    //       What breaks if they are one?)
    //   (b) state register + a timer register, in always_ff (reset -> first state).
    //   (c) always_comb next-state logic: default to staying put, and move
    //       on when the timer has counted the state's duration in ticks.
    //   (d) Moore outputs (ns_rgb, ew_rgb): an always_comb case on the state
    //       only. Give every output a default first (module 2!).
    // Hints as questions: Does the timer reset when the state changes, or
    // count down from a value loaded on entry? What happens on a cycle where
    // tick=0?
    //
    // TODO(task 2): walk, as a Mealy output from the state and `ped`.

    // ---- placeholder: delete once you write the real logic ----
    assign ns_rgb = 3'b000;
    assign ew_rgb = 3'b000;
    assign walk   = 1'b0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, clk, rst, tick, ped,
                             GREEN_TICKS[0], YELLOW_TICKS[0], ALL_RED_TICKS[0]};
endmodule
