// debounce: q follows d, but only changes to d's value after d has held
// that new value for STABLE_CYCLES consecutive clock cycles. Shorter blips
// are ignored. d is already synchronized. q = 0 after reset.
// Board: STABLE_CYCLES = 1_000_000 (10 ms). Tests: 16.
module debounce #(
    parameter int STABLE_CYCLES = 1_000_000
) (
    input  logic clk,
    input  logic rst,
    input  logic d,
    output logic q
);
    logic[31:0] num_cycles;
    logic prev_value;
    always_ff @(posedge clk) begin 
        prev_value <= d;
        if (rst == 1'b1) begin 
            q <= '0;
            num_cycles <= 1'b1;
        end
        else begin 
            if (d == prev_value) begin 
                num_cycles <= num_cycles + 1;
                if (num_cycles + 1 >= STABLE_CYCLES) q <= d;
            end else num_cycles <= 1'b1;
        end
    end
endmodule
