// Task 3: map tilt to square velocity (combinational).
//
//   |a| < DEADZONE  -> velocity 0 (so a board lying flat doesn't drift)
//   otherwise       -> a >>> SHIFT (arithmetic shift: keeps the sign),
//                      clamped to the 4-bit signed range -8..7
// One of each for x and y. On the board you may find the square moves the
// wrong way on one axis: fix that in the board top, not here.
module tilt_to_velocity #(
    parameter int SHIFT    = 3,
    parameter int DEADZONE = 8
) (
    input  logic signed [7:0] accel_x,
    input  logic signed [7:0] accel_y,
    output logic signed [3:0] vel_x,
    output logic signed [3:0] vel_y
);
    // TODO(task 3): write a function that does one axis, call it twice.
    // Questions: what is -1 >>> 3? And -1 >> 3 with an 8-bit value? Which
    // is "rounding" the way you want near zero, and does the deadzone
    // make that question moot?

    // ---- placeholder: delete once you write the real logic ----
    assign vel_x = '0;
    assign vel_y = '0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, accel_x, accel_y, SHIFT[0], DEADZONE[0]};
endmodule
