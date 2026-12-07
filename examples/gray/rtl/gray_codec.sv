// Throwaway example used to prove the toolchain works. It is NOT one of the
// tutorial tasks, so it is complete.
//
// Converts binary to Gray code and back. In Gray code, consecutive values
// differ in exactly one bit.
module gray_codec #(
    parameter int WIDTH = 4
) (
    input  logic [WIDTH-1:0] gray_i,     // gray in
    output logic [WIDTH-1:0] bin_o,    // Binary of gray_i
    output logic [WIDTH-1:0] roundtrip_o // bin_o converted back to gray
);
    assign roundtrip_o = bin_o ^ (bin_o >> 1);

    always_comb begin
        bin_o[WIDTH-1] = gray_i[WIDTH-1];
        for (int i = WIDTH - 2; i >= 0; i--) begin
            bin_o[i] = bin_o[i+1] ^ gray_i[i];
        end
    end
endmodule
