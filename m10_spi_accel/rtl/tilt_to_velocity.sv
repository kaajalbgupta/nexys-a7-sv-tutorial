// tilt_to_velocity: map tilt to square velocity (combinational).
//
//   |a| < DEADZONE  -> velocity 0 (so a board lying flat doesn't drift)
//   otherwise       -> a >>> SHIFT (arithmetic shift: keeps the sign),
//                      clamped to the 4-bit signed range -8..7
// The same mapping for x and y.
module tilt_to_velocity #(
    parameter int SHIFT    = 3,
    parameter int DEADZONE = 8
) (
    input  logic signed [7:0] accel_x,
    input  logic signed [7:0] accel_y,
    output logic signed [3:0] vel_x,
    output logic signed [3:0] vel_y
);
    // TODO(task 3): implement the tilt mapping (spec in the header).
    // ---- placeholder: replace this block with your design ----
    assign vel_x = '0;
    assign vel_y = '0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, accel_x, accel_y, SHIFT[0], DEADZONE[0]};
    // ---- end placeholder ----
endmodule
