// Board top: bit_tricks.  make bit M=m2 B=bits
//   SW[7:0]   = a
//   SW[15:14] chooses what the 16 LEDs show:
//     00: zext   01: sext   10: doubled   11: {nib_swap, reversed}
//   parity lights the decimal point of the rightmost digit.
module m2_bits (
    input  logic [15:0] SW,
    output logic [15:0] LED,
    output logic [7:0]  AN,
    output logic        CA, CB, CC, CD, CE, CF, CG, DP
);
    logic [15:0] zext, sext, doubled;
    logic [7:0]  nib_swap, reversed;
    logic        parity;
    bit_tricks u_bits (
        .a(SW[7:0]), .zext, .sext, .nib_swap, .reversed, .doubled, .parity
    );

    always_comb begin
        case (SW[15:14])
            2'b00: LED = zext;
            2'b01: LED = sext;
            2'b10: LED = doubled;
            2'b11: LED = {nib_swap, reversed};
        endcase
    end

    // The display is active-low: digit 0's anode on, segments off, DP = parity.
    assign AN = 8'b1111_1110;
    assign {CG, CF, CE, CD, CC, CB, CA} = '1;
    assign DP = ~parity;

    logic unused;
    assign unused = &{1'b0, SW[13:8]};
endmodule
