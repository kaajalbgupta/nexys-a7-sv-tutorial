// Task 4: hex digit -> 7-segment pattern.
//
// Segment names (standard):      Bit order of seg_n:
//        aaa                       seg_n[0] = a (CA on the board)
//       f   b                      seg_n[1] = b (CB)
//       f   b                      ...
//        ggg                       seg_n[6] = g (CG)
//       e   c
//       e   c
//        ddd
//
// The Nexys A7 cathodes are ACTIVE-LOW: a segment lights when its bit is 0.
// That's why the output is called seg_n ("_n" = active-low by convention).
//
// Module 6 reuses this decoder to drive all eight digits.
module seven_seg_decoder (
    input  logic [3:0] hex,
    output logic [6:0] seg_n
);
    always_comb begin
        // TODO(task 4): a case statement covering 0-9 and A-F
        // (display b and d in lowercase so they don't look like 8 and 0).
        // Tip: write the active-HIGH pattern {g,f,e,d,c,b,a} in each branch and
        // invert once at the end. Why is that less error-prone?

        // ---- placeholder: delete once you write the real logic ----
        seg_n = '1;  // all segments off
    end

    logic unused_inputs;  // placeholder: delete once you use hex
    assign unused_inputs = &{1'b0, hex};
endmodule
