// seven_seg_decoder: hex digit (0-F) -> 7-segment pattern.
//
// Segment names:         Bit order of seg_n:
//        aaa               seg_n[0] = a (CA on the board)
//       f   b              seg_n[1] = b (CB)
//       f   b              ...
//        ggg               seg_n[6] = g (CG)
//       e   c
//       e   c
//        ddd
//
// The Nexys A7 cathodes are ACTIVE-LOW: a segment lights when its bit is 0.
// b and d are displayed in lowercase. Module 6 reuses this decoder.
module seven_seg_decoder (
    input  logic [2:0] hex,
    output logic [6:0] seg_n
);
    always_comb begin
        case (hex)
            3'b000: seg_n = 7'b1000000;
            3'b001: seg_n = 7'b1111001;
            3'b010: seg_n = 7'b0100100;
            3'b011: seg_n = 7'b0110000;
            3'b100: seg_n = 7'b0011001;
            3'b101: seg_n = 7'b0010010;
            3'b110: seg_n = 7'b0000010;
            3'b111: seg_n = 7'b1111000;
        endcase
    end
endmodule
