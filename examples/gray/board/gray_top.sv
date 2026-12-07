// Board top for the toolchain example (complete; not a tutorial task).
//   LED[7:0]  = Gray code of SW[7:0]
//   LED[15:8] = that Gray code decoded back to binary (should equal SW[7:0])
//   LED16_B   = blinks about once a second, proving the 100 MHz clock runs
module gray_top (
    input  logic        CLK100MHZ,
    input  logic        CPU_RESETN,
    input  logic [15:0] SW,
    output logic [15:0] LED,
    output logic        LED16_B
);
    gray_codec #(.WIDTH(8)) u_gray (
        .gray_i      (SW[7:0]),
        .bin_o     (LED[15:8]),
        .roundtrip_o(LED[7:0])
    );

    logic [26:0] blink_count;
    always_ff @(posedge CLK100MHZ) begin
        if (!CPU_RESETN) blink_count <= '0;
        else             blink_count <= blink_count + 1'b1;
    end
    assign LED16_B = blink_count[26];

    logic unused_sw;
    assign unused_sw = &{1'b0, SW[15:8]};
endmodule
