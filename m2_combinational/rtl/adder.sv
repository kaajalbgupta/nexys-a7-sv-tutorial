// adder: {cout, sum} = a + b + cin, for any WIDTH.
module adder #(
    parameter int WIDTH = 8
) (
    input  logic [WIDTH-1:0] a,
    input  logic [WIDTH-1:0] b,
    input  logic             cin,
    output logic [WIDTH-1:0] sum,
    output logic             cout
);
    logic carries[WIDTH:0];
    assign carries[0] = cin;
    assign cout = carries[WIDTH];
    for (genvar i = 0; i < WIDTH; i++) begin : g_bit
        full_adder u_full_ader (
            .a(a[i]),
            .b(b[i]),
            .cin(carries[i]),
            .cout(carries[i+1]),
            .s(sum[i])
        );
    end
endmodule
