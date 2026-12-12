// mux2: y = d0 when sel == 0, d1 when sel == 1. Write it with the ?: operator.
module mux2 #(
    parameter int WIDTH = 8
) (
    input  logic             sel,
    input  logic [WIDTH-1:0] d0,
    input  logic [WIDTH-1:0] d1,
    output logic [WIDTH-1:0] y
);
    always_comb begin 
        case (sel)
            1'b0: y = d0;
            1'b1: y = d1;
        endcase
    end
endmodule
