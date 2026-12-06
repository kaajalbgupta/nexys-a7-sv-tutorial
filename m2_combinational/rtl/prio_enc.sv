// Task 5: priority encoder, and a deliberate latch.
//
// req[3:0] are four request lines. idx is the index of the highest-numbered
// request that is set, and valid says whether any request is set.
//   req = 4'b0110 -> idx = 2, valid = 1
//   req = 4'b0000 -> valid = 0 (idx: your choice, but it must be *something*)
module prio_enc (
    input  logic [3:0] req,
    output logic [1:0] idx,
    output logic       valid
);
    always_comb begin
        // TODO(task 5a): write it as an if / else if / ... chain that
        // starts from req[3].
        //
        // TODO(task 5b): now break it on purpose. Delete the final `else` (or
        // don't assign idx when req == 0) and run `make lint M=m2`. What does
        // the linter report? Then run `make bit M=m2` with prio_enc instantiated
        // in the board top: what does Vivado's summary say about latches?
        //
        // TODO(task 5c): fix it again, in two different ways:
        //   - assign a default value to every output at the top of the block
        //   - make sure every path assigns every output
        // Which style is easier to keep correct as the logic grows?

        // ---- placeholder: delete once you write the real logic ----
        idx   = '0;
        valid = 1'b0;
    end

    logic unused_inputs;  // placeholder: delete once you use req
    assign unused_inputs = &{1'b0, req};
endmodule
