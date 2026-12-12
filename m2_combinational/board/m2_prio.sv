// Board top: priority encoder.  make bit M=m2 B=prio
//   SW[3:0] = req
//   LED[1:0] = idx, LED[2] = valid
// Task 5's latch experiment builds this top: the build summary counts latches.
module m2_prio (
    input  logic [3:0] SW,
    output logic [2:0] LED
);
    prio_enc u_pe (.req(SW), .idx(LED[1:0]), .valid(LED[2]));
endmodule
