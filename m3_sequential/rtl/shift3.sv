// Task 2: blocking (=) vs nonblocking (<=), seen in a waveform.
//
// Both outputs are meant to be a 3-stage shift register: d appears at the
// output three clock edges later. Write the same three lines twice, once
// with <= (q_nb) and once with = (q_blk), and compare them in the waves.
module shift3 (
    input  logic clk,
    input  logic d,
    output logic q_nb,   // stages s1 -> s2 -> s3, written with <=
    output logic q_blk   // stages b1 -> b2 -> b3, written with =
);
    // TODO(task 2a): declare s1, s2, s3 and write an always_ff using <=:
    //     s1 <= d;  s2 <= s1;  s3 <= s2;   then q_nb = s3.
    // TODO(task 2b): declare b1, b2, b3 and write a second always_ff with the
    // same three lines but using = instead of <=.
    //
    // Before running: predict how many cycles of delay each output has.
    // Afterwards: run `make lint M=m3`. Which warning appears, and why does
    // the linter consider it a mistake? (Delete 2b once you've seen it.)

    // ---- placeholder: delete once you write the real logic ----
    assign q_nb  = 1'b0;
    assign q_blk = 1'b0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, clk, d};
endmodule
