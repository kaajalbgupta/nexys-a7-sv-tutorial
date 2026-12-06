// Task 2: binary to BCD ("double dabble"), so the display can show decimal.
//
// bcd holds five decimal digits, 4 bits each: bcd[3:0] = ones,
// bcd[7:4] = tens, ... bcd[19:16] = ten-thousands. 16 bits max is 65535,
// so five digits are enough.
//
// Algorithm, for a 16-bit input: start with bcd = 0. For each input bit, MSB
// first: (1) every BCD digit that is >= 5 gets 3 added to it, (2) shift
// {bcd, remaining bits} left by one. After 16 shifts, bcd is the answer.
// Work through one small example on paper (say, 0x00FF) before coding.
module bin2bcd (
    input  logic [15:0] bin,
    output logic [19:0] bcd
);
    // TODO(task 2): implement it combinationally: an always_comb with a
    // `for` loop over the 16 bits and an inner loop over the digits. Loops in
    // always_comb unroll into hardware. How much hardware will this become?
    // (Look at utilization.rpt after make bit.)

    // ---- placeholder: delete once you write the real logic ----
    assign bcd = '0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, bin};
endmodule
