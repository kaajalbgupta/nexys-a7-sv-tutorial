// regfile: the RISC-V (RV32) register file, x0 to x31, 32 bits each.
//   read:  rdata1 = register raddr1 and rdata2 = register raddr2,
//          combinationally: in the same cycle, with no clock edge
//   write: we = 1 -> register waddr = wdata at the clock edge
//   x0 always reads 0. Writes to x0 are ignored.
//   During the cycle that writes a register, reading it still gives the old
//   value. The new value appears after the clock edge.
//   There is no reset. x1 to x31 are undefined until written.
module regfile (
    input  logic        clk,
    input  logic        we,
    input  logic [4:0]  waddr,
    input  logic [31:0] wdata,
    input  logic [4:0]  raddr1,
    input  logic [4:0]  raddr2,
    output logic [31:0] rdata1,
    output logic [31:0] rdata2
);
    parameter WIDTH = 32, DEPTH = 32;
    logic[WIDTH-1:0] registers [DEPTH];

    always_comb begin 
        rdata1 = registers[raddr1];
        rdata2 = registers[raddr2];
    end

    always_ff @(posedge clk) begin 
        if (we & waddr != 0) registers[waddr] = wdata;
    end
endmodule
