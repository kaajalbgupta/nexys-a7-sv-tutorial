// Board wrapper for module 1 (complete: just pin plumbing).
//   LED[7:0]  <- sw_led(SW[7:0])
//   LED[8..13] <- gates(SW[8], SW[9]): and, or, xor, nand, nor, not a
//   LED[14]   <- majority(SW[10], SW[11], SW[12])
//   LED[15]   off
module m1_top (
    input  logic [15:0] SW,
    output logic [15:0] LED
);
    sw_led u_sw_led (.sw(SW[7:0]), .led(LED[7:0]));

    gates u_gates (
        .a(SW[8]), .b(SW[9]),
        .y_and(LED[8]), .y_or(LED[9]), .y_xor(LED[10]),
        .y_nand(LED[11]), .y_nor(LED[12]), .y_not_a(LED[13])
    );

    majority u_majority (.a(SW[10]), .b(SW[11]), .c(SW[12]), .y(LED[14]));

    assign LED[15] = 1'b0;

    logic unused_sw;
    assign unused_sw = &{1'b0, SW[15:13]};
endmodule
