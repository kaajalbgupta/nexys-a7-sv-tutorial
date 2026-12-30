// fifo: synchronous first-in first-out queue with valid/ready on both sides.
//   in:    in_data is stored on a cycle where in_valid && in_ready
//   out:   the oldest word is removed on a cycle where out_valid && out_ready
//   in_ready  = 1 exactly when count < DEPTH
//   out_valid = 1 exactly when count > 0
//   out_data  = the oldest word, whenever out_valid = 1 (before it's removed)
//   count     = number of words stored, 0 to DEPTH
//   Storing and removing in the same cycle leaves count unchanged.
//   rst empties the queue.
module fifo #(
    parameter int WIDTH = 8,
    parameter int DEPTH = 16         // a power of 2, >= 2
) (
    input  logic                   clk,
    input  logic                   rst,
    input  logic [WIDTH-1:0]       in_data,
    input  logic                   in_valid,
    output logic                   in_ready,
    output logic [WIDTH-1:0]       out_data,
    output logic                   out_valid,
    input  logic                   out_ready,
    output logic [$clog2(DEPTH):0] count
);
    // TODO(task 4): implement the FIFO (spec in the header).
    // ---- placeholder: replace this block with your design ----
    assign in_ready  = 1'b0;
    assign out_data  = '0;
    assign out_valid = 1'b0;
    assign count     = '0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, clk, rst, in_data, in_valid, out_ready};
    // ---- end placeholder ----
endmodule
