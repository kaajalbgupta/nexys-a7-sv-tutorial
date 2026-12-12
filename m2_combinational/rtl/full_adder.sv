// full_adder: one bit of an adder. {cout, s} = a + b + cin.
//   s    = 1 when an odd number of a, b, cin are 1
//   cout = 1 when at least two of a, b, cin are 1 (m1's majority)
// Write it with gate operators (&, |, ^), not +: adder.sv chains WIDTH of these.
module full_adder (
    input  logic a,
    input  logic b,
    input  logic cin,
    output logic s,
    output logic cout
);
    assign s = a ^ b ^ cin;
    assign cout = (a & b) | (b & cin) | (a & cin);
endmodule
