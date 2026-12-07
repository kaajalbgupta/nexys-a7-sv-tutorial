// majority: y = 1 when at least two of a, b, c are 1.
module majority (
    input  logic a,
    input  logic b,
    input  logic c,
    output logic y
);
    assign y = (a & b) | (b & c) | (a & c);
endmodule
