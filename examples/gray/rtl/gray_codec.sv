// Throwaway example used to prove the toolchain works. It is NOT one of the
// tutorial tasks, so it is complete.
//
// Converts binary to Gray code and back. In Gray code, consecutive values
// differ in exactly one bit.
module gray_codec #(
    parameter int WIDTH = 4
) (
    input  logic [WIDTH-1:0] bin_i,     // binary in
    output logic [WIDTH-1:0] gray_o,    // Gray code of bin_i
    output logic [WIDTH-1:0] roundtrip_o // gray_o converted back to binary
);
    assign gray_o = bin_i ^ (bin_i >> 1);

    always_comb begin
        roundtrip_o[WIDTH-1] = gray_o[WIDTH-1];
        for (int i = WIDTH - 2; i >= 0; i--) begin
            roundtrip_o[i] = roundtrip_o[i+1] ^ gray_o[i];
        end
    end
endmodule
