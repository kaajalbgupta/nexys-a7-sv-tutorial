// divider_nr: unsigned non-restoring divider, one quotient bit per step.
// (The FPGA Programming Handbook, chapter 5, figure 5.13.)
//
//   quotient = dividend / divisor, remainder = dividend % divisor
//
// Handshake:
//   - start is a 1-cycle pulse, given only while the divider is idle
//   - dividend and divisor are held steady from start until done
//   - done is a 1-cycle pulse; quotient and remainder are valid in that
//     cycle and keep their values until the next start
//   - done comes at most 4*BITS + 4 cycles after start
//   - divisor = 0: quotient and remainder can be anything, but done must
//     still come
//
// The intermediate remainder needs one bit more than BITS: why?
module divider_nr #(
    parameter int BITS = 16
) (
    input  logic            clk,
    input  logic            rst,
    input  logic            start,
    input  logic [BITS-1:0] dividend,
    input  logic [BITS-1:0] divisor,
    output logic            done,
    output logic [BITS-1:0] quotient,
    output logic [BITS-1:0] remainder
);
    logic[2*BITS:0] rq, next_rq;
    logic[BITS-1:0] num_cycles;
    logic running;
    logic[BITS:0] curr_remainder;
    logic[BITS-1:0] curr_quotient;

    always_comb begin 
        curr_remainder = '0;
        curr_quotient = '0;
        if (!running) next_rq = '0;
        else if (num_cycles == BITS) begin 
            // on the last cycle, just adjust the remainder if it is negative
            next_rq = rq;
            {curr_remainder, curr_quotient} = next_rq;
            if (next_rq[2*BITS]) curr_remainder = curr_remainder + divisor;
            next_rq = {curr_remainder, curr_quotient};
        end else begin
            // on cycles 0 to BITS - 1, do the standard left-shifting and adjusting
            next_rq = rq << 1;
            {curr_remainder, curr_quotient} = next_rq;

            if (rq[2*BITS]) curr_remainder = curr_remainder + divisor;
            else curr_remainder = curr_remainder - divisor;
            curr_quotient[0] = ~curr_remainder[BITS]; // update the next bit in the quotient

            next_rq = {curr_remainder, curr_quotient};
        end
    end
    
    always_ff @(posedge clk) begin 
        done <= '0;
        if (rst) begin 
            rq <= '0;
            num_cycles <= '0;
            running <= '0;
        end else if (start & !running) begin 
            rq <= dividend; // will zero-extend the remainder
            num_cycles <= '0;
            running <= 1;
        end else if (running) begin 
            num_cycles <= num_cycles + 1;
            rq <= next_rq;
            if (num_cycles == BITS) begin 
                done <= 1;
                running <= '0;
            end 
        end
    end

    logic discard;
    assign {discard, remainder, quotient} = rq;
endmodule
