// Board wrapper for module 2 (complete: just pin plumbing).
//   LED[7:0] = SW[7:0] + SW[15:8] + BTNC (carry in)
//   LED[8]   = carry out
//   LED[15:9] off
// Task 5b: to see Vivado's latch report, temporarily instantiate prio_enc
// here (e.g. on SW[3:0] -> LED[11:9]), add rtl/prio_enc.sv to BOARD_SRCS in
// module.mk, and run `make bit M=m2`.
module m2_top (
    input  logic [15:0] SW,
    input  logic        BTNC,
    output logic [15:0] LED
);
    adder #(.WIDTH(8)) u_adder (
        .a   (SW[7:0]),
        .b   (SW[15:8]),
        .cin (BTNC),
        .sum (LED[7:0]),
        .cout(LED[8])
    );

    assign LED[15:9] = '0;
endmodule
