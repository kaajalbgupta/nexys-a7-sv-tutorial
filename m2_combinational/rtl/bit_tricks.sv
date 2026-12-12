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
    assign zext = signed'({1'b0, a});
    assign sext = signed'(a);
    assign nib_swap = {a[3:0], a[7:4]};
    assign reversed = {a[0], a[1], a[2], a[3], a[4], a[5], a[6], a[7]};
    assign doubled = {a, a};
    assign parity = a[0] ^ a[1] ^ a[2] ^ a[3] ^ a[4] ^ a[5]^ a[6]^ a[7];
endmodule
