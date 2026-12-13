// calc_pkg: types and functions shared by the calculator and its board top.
// Compile this file before any file that imports it.
package calc_pkg;

    // The operation waiting to be applied (OP_NONE = nothing pending).
    typedef enum logic [2:0] {
        OP_NONE,
        OP_ADD,
        OP_SUB,
        OP_MULT,
        OP_DIV
    } op_t;

    // apply_op: acc <op> sw for OP_ADD, OP_SUB and OP_MULT, unsigned and
    // wrapping to 32 bits. Any other op returns acc unchanged. (Division
    // takes many cycles, so it can't be a function: it's divider_nr.sv.)
    function automatic logic [31:0] apply_op(op_t op, logic [31:0] acc, logic [15:0] sw);
        // TODO(task 5)
        // ---- placeholder: replace this block with your design ----
        return {31'b0, &{1'b0, op, acc, sw}};   // always 0; uses every argument
        // ---- end placeholder ----
    endfunction

endpackage
