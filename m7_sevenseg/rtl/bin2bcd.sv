// bin2bcd: binary to binary-coded decimal, combinational.
// bcd holds five decimal digits, 4 bits each: bcd[3:0] = ones,
// bcd[7:4] = tens, ... bcd[19:16] = ten-thousands.
module bin2bcd (
    input  logic [15:0] bin,
    output logic [19:0] bcd
);
    // TODO(task 2): implement the binary-to-BCD conversion (spec in the header).
    // ---- placeholder: replace this block with your design ----
    assign bcd = '0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, bin};
    // ---- end placeholder ----
endmodule
