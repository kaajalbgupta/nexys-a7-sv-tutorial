// Board top: the five-function calculator from the FPGA Programming
// Handbook's project 2.  make bit M=m2 B=calc
//   SW[15:8] = A, SW[7:0] = B. Hold a button to choose what the LEDs show:
//
//   BTNC  A * B                (unsigned, 16 bits)
//   BTNU  leading_one(SW)      (all 16 switches)
//   BTND  num_ones(SW)         (all 16 switches)
//   BTNL  A + B                (signed, sign-extended to 16 bits)
//   BTNR  A - B                (signed, sign-extended to 16 bits)
//   none  all LEDs off
//
// If several buttons are held, the first one in the list above wins.
module m2_calc #(
    parameter string LOD_SELECTOR = "DOWN_FOR"
) (
    input  logic [15:0] SW,
    input  logic        BTNC,
    input  logic        BTNU,
    input  logic        BTND,
    input  logic        BTNL,
    input  logic        BTNR,
    output logic [15:0] LED
);
    logic [15:0] mult_led, add_led, sub_led;
    logic [4:0]  lod_led, ones_led;

    mult #(.WIDTH(8)) u_mult (.a(SW[15:8]), .b(SW[7:0]), .y(mult_led));
    leading_one #(.WIDTH(16), .SELECTOR(LOD_SELECTOR)) u_lod (.bits(SW), .pos(lod_led));
    num_ones #(.WIDTH(16)) u_ones (.bits(SW), .count(ones_led));
    add_sub #(.WIDTH(8), .SELECTOR("ADD")) u_add (.a(SW[15:8]), .b(SW[7:0]), .y(add_led));
    add_sub #(.WIDTH(8), .SELECTOR("SUB")) u_sub (.a(SW[15:8]), .b(SW[7:0]), .y(sub_led));

    always_comb begin 
        priority case(1'b1)
            BTNC: LED = mult_led;
            BTNU: LED = {11'b0, lod_led};
            BTND: LED = {11'b0, ones_led};
            BTNL: LED = add_led;
            BTNR: LED = sub_led;
            default: LED = '0;
        endcase
    end
endmodule
