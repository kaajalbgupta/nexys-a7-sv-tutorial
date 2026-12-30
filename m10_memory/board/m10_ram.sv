// Board top: look inside a RAM with the switches.
//   make bit M=m10 B=ram
//
//   SW[15:8]   address, for both reading and writing
//   SW[7:0]    data to write
//   BTNC       writes the data to that address
//   LED[7:0]   what the RAM holds at that address
//   LED[15:8]  the address
module m10_ram (
    input  logic        CLK100MHZ,
    input  logic        CPU_RESETN,
    input  logic [15:0] SW,
    input  logic        BTNC,
    output logic [15:0] LED
);
    logic clk, rst;
    assign clk = CLK100MHZ;
    assign rst = ~CPU_RESETN;   // replace with your module-4 reset synchronizer

    // The switches are asynchronous, so synchronize them too.
    logic [15:0] sw_sync;
    for (genvar i = 0; i < 16; i++) begin : g_sw
        sync2 u_sync (.clk, .d(SW[i]), .q(sw_sync[i]));
    end

    logic level, press;
    button_pipeline #(.STABLE_CYCLES(1_000_000)) u_btn (
        .clk, .rst, .btn_async(BTNC), .bypass(1'b0), .level, .press
    );

    ram_sdp #(.WIDTH(8), .DEPTH(256)) u_ram (
        .clk, .we(press), .waddr(sw_sync[15:8]), .wdata(sw_sync[7:0]),
        .raddr(sw_sync[15:8]), .rdata(LED[7:0])
    );
    assign LED[15:8] = sw_sync[15:8];

    logic unused_level;
    assign unused_level = level;
endmodule
