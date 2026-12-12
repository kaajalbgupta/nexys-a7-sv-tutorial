// Board top: 7-segment decoder.  make bit M=m2 B=seg
//   SW[2:0]  = the digit to show (0-7)
//   SW[15:8] = which digits are on (SW8 = rightmost digit ... SW15 = leftmost)
//   LED      = the switches, for reference
// Every digit that's on shows the same pattern: all digits share the segment
// lines CA-CG. Module 6 time-multiplexes them to show different digits.
module m2_seg (
    input  logic [15:0] SW,
    output logic [15:0] LED,
    output logic [7:0]  AN,
    output logic        CA, CB, CC, CD, CE, CF, CG, DP
);
    logic [6:0] seg_n;
    seven_seg_decoder u_dec (.hex(SW[2:0]), .seg_n);

    assign {CG, CF, CE, CD, CC, CB, CA} = seg_n;
    assign DP  = 1'b1;          // decimal point off (active-low)
    assign AN  = ~SW[15:8];     // anodes are active-low too
    assign LED = SW;

    logic unused;
    assign unused = &{1'b0, SW[7:3]};
endmodule
