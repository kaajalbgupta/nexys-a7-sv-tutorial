// Board top: a light show stored in a ROM.
//   make bit M=m10 B=show
//
// A counter steps through the 32 words of board/show.mem, 8 per second, and
// each word is the pattern for the 16 LEDs. Edit show.mem and rebuild to
// change the show: new behaviour, same hardware.
//   CPU_RESETN (red button) restarts it
module m10_show #(
    parameter int STEP_DIV = 12_500_000      // 100 MHz / 12.5 M = 8 Hz
) (
    input  logic        CLK100MHZ,
    input  logic        CPU_RESETN,
    output logic [15:0] LED
);
    logic clk, rst;
    assign clk = CLK100MHZ;
    assign rst = ~CPU_RESETN;   // replace with your module-4 reset synchronizer

    logic       step;
    logic [4:0] addr;
    strobe_gen #(.DIV(STEP_DIV)) u_step (.clk, .rst, .tick(step));
    counter #(.WIDTH(5)) u_addr (.clk, .rst, .en(step), .count(addr));

    // scripts/build.tcl gives Vivado the .mem file, so its name is enough.
    rom_sync #(.WIDTH(16), .DEPTH(32), .INIT_FILE("show.mem")) u_rom (
        .clk, .addr, .data(LED)
    );
endmodule
