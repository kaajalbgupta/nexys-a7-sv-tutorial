// Board top: mux2 and mux4 side by side.  make bit M=m2 B=mux
// The switches are four 4-bit inputs: SW[3:0], SW[7:4], SW[11:8], SW[15:12].
//   LED[3:0]   = mux2: SW[3:0] normally, SW[7:4] while BTNC is held
//   LED[15:12] = mux4: sel = {BTNL, BTNR}, so
//                no button = SW[3:0], BTNR = SW[7:4], BTNL = SW[11:8], both = SW[15:12]
module m2_mux (
    input  logic [15:0] SW,
    input  logic        BTNC,
    input  logic        BTNL,
    input  logic        BTNR,
    output logic [15:0] LED
);
    mux2 #(.WIDTH(4)) u_mux2 (
        .sel(BTNC), .d0(SW[3:0]), .d1(SW[7:4]), .y(LED[3:0])
    );

    mux4 #(.WIDTH(4)) u_mux4 (
        .sel({BTNL, BTNR}),
        .d0(SW[3:0]), .d1(SW[7:4]), .d2(SW[11:8]), .d3(SW[15:12]),
        .y(LED[15:12])
    );

    assign LED[11:4] = '0;
endmodule
