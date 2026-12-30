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
    // TODO(task 3): implement the register file (spec in the header).
    // ---- placeholder: replace this block with your design ----
    assign rdata1 = '0;
    assign rdata2 = '0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, clk, we, waddr, wdata, raddr1, raddr2};
    // ---- end placeholder ----
endmodule
