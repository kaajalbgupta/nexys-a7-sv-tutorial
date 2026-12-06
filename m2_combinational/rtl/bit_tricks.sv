// Task 1: widths, slicing, concatenation, replication.
//
// Every output is a rearrangement of the 8-bit input `a`. No gates beyond XOR
// are needed: on an FPGA most of these are just wires.
module bit_tricks (
    input  logic [7:0]  a,
    output logic [15:0] zext,      // a zero-extended to 16 bits
    output logic [15:0] sext,      // a sign-extended to 16 bits (a is two's complement)
    output logic [7:0]  nib_swap,  // high and low nibbles swapped: 0xAB -> 0xBA
    output logic [7:0]  reversed,  // bit order reversed: bit 0 <-> bit 7, ...
    output logic [15:0] doubled,   // a written twice: 0xAB -> 0xABAB
    output logic        parity     // 1 if a has an odd number of 1 bits
);
    // TODO(task 1): one `assign` each. Useful syntax:
    //   a[7:4]          a slice           {x, y}     concatenation
    //   {4{x}}          replication       ^a         XOR-reduce all bits of a
    // Questions to ask yourself:
    //   - For sext, which bit of `a` gets copied into the new upper bits?
    //   - For reversed, can you write it with a for loop in always_comb?
    //   - What happens if you write `assign zext = a;`? (Try it and lint:
    //     what does Verilator say, and is the result what you wanted?)

    // ---- placeholder: delete once you write the real logic ----
    assign zext     = '0;
    assign sext     = '0;
    assign nib_swap = '0;
    assign reversed = '0;
    assign doubled  = '0;
    assign parity   = 1'b0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, a};
endmodule
