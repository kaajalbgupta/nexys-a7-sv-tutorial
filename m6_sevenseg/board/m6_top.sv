// Board wrapper for module 6: the 8-digit display.
//   SW[15] = 0: digits 3..0 show SW[14:0] in hex; digits 7..4 count seconds (hex)
//   SW[15] = 1: digits 4..0 show SW[14:0] in decimal (bin2bcd), digits 7..5 blank
//   The decimal point on digit 4 marks the boundary in hex mode.
module m6_top (
    input  logic        CLK100MHZ,
    input  logic        CPU_RESETN,
    input  logic [15:0] SW,
    output logic [7:0]  AN,
    output logic        CA, CB, CC, CD, CE, CF, CG, DP
);
    logic clk, rst;
    assign clk = CLK100MHZ;
    assign rst = ~CPU_RESETN;   // replace with your module-4 reset synchronizer

    logic tick_1hz;
    logic [15:0] seconds;
    strobe_gen #(.DIV(100_000_000)) u_1hz (.clk, .rst, .tick(tick_1hz));
    counter #(.WIDTH(16)) u_sec (.clk, .rst, .en(tick_1hz), .count(seconds));

    logic [19:0] bcd;
    bin2bcd u_bcd (.bin({1'b0, SW[14:0]}), .bcd);

    logic [31:0] value;
    logic [7:0]  blank, dp_on;
    always_comb begin
        if (SW[15]) begin
            value = {12'h000, bcd};
            blank = 8'b1110_0000;
            dp_on = 8'b0000_0000;
        end else begin
            value = {seconds, 1'b0, SW[14:0]};
            blank = 8'b0000_0000;
            dp_on = 8'b0001_0000;
        end
    end

    logic [6:0] seg_n;
    sevenseg_mux #(.REFRESH_DIV(100_000)) u_disp (
        .clk, .rst, .value, .blank, .dp(dp_on), .an_n(AN), .seg_n, .dp_n(DP)
    );
    assign {CG, CF, CE, CD, CC, CB, CA} = seg_n;
endmodule
