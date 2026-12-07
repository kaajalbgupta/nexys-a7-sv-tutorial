// prio_enc: priority encoder.
//   idx   = index of the highest-numbered bit of req that is 1
//   valid = 1 if any bit of req is 1
//   req = 4'b0110 -> idx = 2, valid = 1
//   req = 4'b0000 -> valid = 0 (idx is don't-care, but must not be X)
// Write it with always_comb.
module prio_enc (
    input  logic [3:0] req,
    output logic [1:0] idx,
    output logic       valid
);
    // TODO(task 5): an always_comb block that assigns idx and valid on
    // every path. Then break it on purpose so it infers a latch (see the
    // README), and fix it again. Delete the placeholder block below.
    // ---- placeholder: replace this block with your design ----
    assign idx   = '0;
    assign valid = 1'b0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, req};
    // ---- end placeholder ----
endmodule
