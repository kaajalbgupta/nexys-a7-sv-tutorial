// num_ones: how many bits of `bits` are 1 (a "population count").
//   e.g. WIDTH=16: bits = 16'h0000 -> count = 0, bits = 16'hFFFF -> count = 16
module num_ones #(
    parameter int WIDTH = 16
) (
    input  logic [WIDTH-1:0]           bits,
    output logic [$clog2(WIDTH+1)-1:0] count
);
    always_comb begin 
        count = '0;
        for (int i = 0; i < WIDTH; i++) begin 
            if (bits[i] == 1'b1) count++;
        end
    end
endmodule
