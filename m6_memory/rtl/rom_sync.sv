// rom_sync: read-only memory, with its contents loaded from a file.
//   data = word number addr of INIT_FILE, one clock cycle after addr is
//   presented.
//   INIT_FILE is a $readmemh file: one hex word per line, address 0 first.
module rom_sync #(
    parameter int WIDTH = 16,
    parameter int DEPTH = 32,        // a power of 2, >= 2
    parameter     INIT_FILE = "show.mem"
) (
    input  logic                     clk,
    input  logic [$clog2(DEPTH)-1:0] addr,
    output logic [WIDTH-1:0]         data
);
    logic [WIDTH-1:0] mem [DEPTH];
    initial $readmemh(INIT_FILE, mem);

    always_ff @(posedge clk) begin 
        data <= mem[addr];
    end
endmodule
