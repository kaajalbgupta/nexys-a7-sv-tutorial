// gray_cdc: carry a COUNTER's value from the src_clk domain to the dst_clk
// domain using Gray code. (The FPGA Programming Handbook, ch. 4, pp. 140-145.)
//
//   src_data : a counter in the src_clk domain. On each src_clk edge it
//              either stays the same or goes up by 1 (wrapping at 2**WIDTH).
//   dst_data : in the dst_clk domain. Always a value src_data really had,
//              never going backwards, and equal to src_data within a few
//              dst_clk cycles once src_data stops changing. It may skip values
//              when src_data changes faster than dst_clk can follow.
//   src_rst, dst_rst : synchronous resets, each in its own clock domain.
//              After both, dst_data is 0 (the counter is 0 after reset too).
//
// `crossing` is the ONLY signal that may go from the src_clk domain into the
// dst_clk domain. The tests watch it by name, to check that the design is
// safe by construction and not just in simulation:
//   - it changes only at src_clk rising edges
//   - each change flips exactly one bit
// You'll need your sync2 (task 1) and two conversions: binary -> Gray and
// Gray -> binary. Work those out on paper for 3 bits first.
module gray_cdc #(
    parameter int WIDTH = 8
) (
    input  logic             src_clk,
    input  logic             src_rst,
    input  logic [WIDTH-1:0] src_data,
    input  logic             dst_clk,
    input  logic             dst_rst,
    output logic [WIDTH-1:0] dst_data
);
    logic [WIDTH-1:0] crossing;  // src_clk domain; read by the dst_clk domain

    // TODO(task 7): Gray-code src_data into `crossing`, carry it across, and
    // turn it back into binary on the dst_clk side. Delete the placeholder.
    // ---- placeholder: replace this block with your design ----
    assign crossing = '0;
    assign dst_data = crossing;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, src_clk, src_rst, src_data, dst_clk, dst_rst};
    // ---- end placeholder ----
endmodule
