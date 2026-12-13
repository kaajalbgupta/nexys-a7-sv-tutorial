// Test harness only: exposes calc_pkg::apply_op as a module so cocotb can
// drive it. Not part of the design.
module apply_op_wrap
    import calc_pkg::*;
(
    input  logic [2:0]  op,
    input  logic [31:0] acc,
    input  logic [15:0] sw,
    output logic [31:0] y
);
    assign y = apply_op(op_t'(op), acc, sw);
endmodule
