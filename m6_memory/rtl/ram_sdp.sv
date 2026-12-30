// ram_sdp: simple dual-port RAM. One write port and one read port, one clock.
//   write: we = 1 -> mem[waddr] = wdata at the clock edge
//   read:  rdata = mem[raddr], one clock cycle after raddr is presented
//   Reading an address on the same edge that writes it returns the OLD value.
//   There is no reset. Contents are undefined until written.
// It must be possible for Vivado to build this from block RAM.
module ram_sdp #(
    parameter int WIDTH = 8,
    parameter int DEPTH = 256        // a power of 2, >= 2
) (
    input  logic                     clk,
    input  logic                     we,
    input  logic [$clog2(DEPTH)-1:0] waddr,
    input  logic [WIDTH-1:0]         wdata,
    input  logic [$clog2(DEPTH)-1:0] raddr,
    output logic [WIDTH-1:0]         rdata
);
    // ---- placeholder: replace this block with your design ----
    assign rdata = '0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, clk, we, waddr, wdata, raddr};
    // ---- end placeholder ----
endmodule
