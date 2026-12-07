// shift3: two 3-stage shift registers fed by the same input d.
//   q_nb  : stages written with nonblocking assignments (<=)
//   q_blk : the same three stages written with blocking assignments (=)
// (q_blk exists so you can compare the two in a waveform; delete it after.)
module shift3 (
    input  logic clk,
    input  logic d,
    output logic q_nb,
    output logic q_blk
);
    // TODO(task 2): two always_ff blocks, one per output: three stages
    // with <= feeding q_nb, and the same three stages with = feeding q_blk.
    // Delete the placeholder block below.
    // ---- placeholder: replace this block with your design ----
    assign q_nb  = 1'b0;
    assign q_blk = 1'b0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, clk, d};
    // ---- end placeholder ----
endmodule
