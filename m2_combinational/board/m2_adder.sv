// Board top: adder.  make bit M=m2 B=adder
//   LED[7:0] = SW[7:0] + SW[15:8] + BTNC (carry in)
//   LED[8]   = carry out
module m2_adder (
    input  logic [15:0] SW,
    input  logic        BTNC,
    output logic [8:0]  LED
);
    adder #(.WIDTH(8)) u_adder (
        .a   (SW[7:0]),
        .b   (SW[15:8]),
        .cin (BTNC),
        .sum (LED[7:0]),
        .cout(LED[8])
    );
endmodule
