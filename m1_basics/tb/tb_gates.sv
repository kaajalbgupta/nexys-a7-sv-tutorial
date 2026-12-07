// tb_gates: a traditional SystemVerilog testbench for gates.sv (no cocotb).
//
// Run:    make svtb M=m1
// Waves:  make waves M=m1 T=svtb
//
// Predict the waveform before running: what will the console print for the
// example vector, and what do the outputs show before the first #10 elapses?
module tb_gates;
    logic a, b;
    logic y_and, y_or, y_xor, y_nand, y_nor, y_not_a;

    gates dut (.*);

    int errors = 0;

    initial begin
        $dumpfile("tb_gates.fst");
        $dumpvars(0, tb_gates);

        $display(" a b | and or xor nand nor not_a");

        // One example vector: apply inputs, wait, print.
        a = 1'b0; b = 1'b0;
        #10;
        $display(" %b %b |  %b   %b   %b    %b    %b     %b",
                 a, b, y_and, y_or, y_xor, y_nand, y_nor, y_not_a);

        for (int i = 0; i < 4; i++) begin 
            a = i & 1;
            b = (i >> 1) & 1;
            #10;
            $display(" %b %b |  %b   %b   %b    %b    %b     %b",
                 a, b, y_and, y_or, y_xor, y_nand, y_nor, y_not_a);
            if (y_and != (a & b) | y_or != (a | b) | y_xor != (a ^ b) | y_nand != ~(a & b) | y_nor != ~(a | b) | y_not_a != ~a) begin 
                $error("mismatch!");
                errors += 1;
            end
        end

        if (errors == 0) $display("tb_gates: no errors detected");
        else             $display("tb_gates: %0d error(s)", errors);
        $finish;
    end
endmodule
