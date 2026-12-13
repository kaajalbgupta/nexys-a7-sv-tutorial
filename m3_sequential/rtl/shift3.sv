// shift3: two 3-stage shift registers fed by the same input d.
//   q_nb  : stages written with nonblocking assignments (<=)
//   q_blk : the same three stages written with blocking assignments (=)
// (q_blk exists so you can compare the two in a waveform; delete it after.)
module shift3 (
    input  logic clk,
    input  logic d,
    output logic q_nb,
    output logic q_blk
);
    always_ff @(posedge clk) begin 
        logic one, two;
        one <= d;
        two <= one;
        q_nb <= two;
    end

    always_ff @(posedge clk) begin 
        logic one, two;
        one = d;
        two = one;
        q_blk = two;
    end
endmodule
