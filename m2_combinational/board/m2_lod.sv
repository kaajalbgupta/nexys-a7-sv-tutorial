// Board top: leading-one detector.  make bit M=m2 B=lod
//   LED[4:0] = leading_one(SW): SW0 alone -> 1, SW15 alone -> 16, none -> 0
// To compare implementations, change SELECTOR below, rebuild, and note the
// LUT count from the build summary each time.
module m2_lod #(
    parameter string SELECTOR = "DOWN_FOR"   // CASE, UNIQUE_CASE, DOWN_FOR, UP_FOR
) (
    input  logic [15:0] SW,
    output logic [4:0]  LED
);
    leading_one #(.WIDTH(16), .SELECTOR(SELECTOR)) u_lod (.bits(SW), .pos(LED));
endmodule
