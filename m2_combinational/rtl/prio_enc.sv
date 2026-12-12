// prio_enc: priority encoder.
//   idx   = index of the highest-numbered bit of req that is 1
//   valid = 1 if any bit of req is 1
//   req = 4'b0110 -> idx = 2, valid = 1
//   req = 4'b0000 -> valid = 0 (idx is don't-care, but must not be X)
// Write it with always_comb.
module prio_enc (
    input  logic [3:0] req,
    output logic [1:0] idx,
    output logic       valid
);
    always_comb begin 
        valid = req[0] | req[1] | req[2] | req[3];
        casez(req)
            4'b1zzz: idx = 2'b11;
            4'b01zz: idx = 2'b10;
            4'b001z: idx = 2'b01;
            4'b0000: idx = 2'b00;
        endcase
    end
endmodule
