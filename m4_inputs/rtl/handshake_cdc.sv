// handshake_cdc: carry ANY value (not only a counter) from the src_clk
// domain to the dst_clk domain, using a request/acknowledge handshake.
// (The FPGA Programming Handbook, ch. 4, pp. 140-145.)
//
//   src_data : any value in the src_clk domain; it may change on any edge.
//   dst_data : in the dst_clk domain. Always a value src_data really had at
//              some src_clk edge, in the same order (values in between may be
//              skipped), and equal to src_data within about 20 cycles of the
//              slower clock once src_data stops changing.
//   src_rst, dst_rst : synchronous resets, each in its own clock domain.
//              After both, dst_data is 0.
//
// `crossing` is the src_clk-domain register holding the value being sent. Its
// bits go to the dst_clk domain WITHOUT synchronizers, which is only safe
// because the design guarantees they aren't changing whenever the dst side
// samples them. The tests watch `crossing` by name and check that:
//   - it changes only at src_clk rising edges
//   - it has been steady for at least one dst_clk period when dst_data takes
//     its value, and stays steady for at least one src_clk period afterwards
// Apart from `crossing`, only single-bit control signals may cross between the
// domains, each through one of your sync2s.
module handshake_cdc #(
    parameter int WIDTH = 8
) (
    input  logic             src_clk,
    input  logic             src_rst,
    input  logic [WIDTH-1:0] src_data,
    input  logic             dst_clk,
    input  logic             dst_rst,
    output logic [WIDTH-1:0] dst_data
);
    logic [WIDTH-1:0] crossing;  // src_clk domain; sampled by the dst_clk domain

    // TODO(task 7): decide when the src side loads `crossing`, how it tells the
    // dst side a new value is waiting, and how the dst side says "got it".
    // Delete the placeholder.
    // ---- placeholder: replace this block with your design ----
    assign crossing = '0;
    assign dst_data = crossing;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, src_clk, src_rst, src_data, dst_clk, dst_rst};
    // ---- end placeholder ----
endmodule
