// bit_tricks: rearrangements of the 8-bit input a.
module bit_tricks (
    input  logic [7:0]  a,
    output logic [15:0] zext,      // a zero-extended to 16 bits
    output logic [15:0] sext,      // a sign-extended to 16 bits (a is two's complement)
    output logic [7:0]  nib_swap,  // high and low nibbles swapped: 0xAB -> 0xBA
    output logic [7:0]  reversed,  // bit order reversed: bit 0 <-> bit 7, ...
    output logic [15:0] doubled,   // a written twice: 0xAB -> 0xABAB
    output logic        parity     // 1 if a has an odd number of 1 bits
);
    // TODO(task 1): one expression per output.
    // Delete the placeholder block below once every output is driven.
    // ---- placeholder: replace this block with your design ----
    assign {zext, sext, nib_swap, reversed, doubled, parity} = '0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, a};
    // ---- end placeholder ----
endmodule
