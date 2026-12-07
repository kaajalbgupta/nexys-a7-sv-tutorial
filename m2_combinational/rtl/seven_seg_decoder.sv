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
    input  logic [3:0] hex,
    output logic [6:0] seg_n
);
    // TODO(task 4): an always_comb case statement with one entry per hex
    // digit 0-F. Delete the placeholder block below.
    // ---- placeholder: replace this block with your design ----
    assign seg_n = '1;  // all segments off
    logic unused_inputs;
    assign unused_inputs = &{1'b0, hex};
    // ---- end placeholder ----
endmodule
