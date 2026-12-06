// Task 5: a traditional SystemVerilog testbench (no cocotb).
//
// Run it with:   make svtb M=m1
// Waves:         make waves M=m1 T=svtb
//
// A testbench is a module with no ports. It declares signals, instantiates the
// design under test (DUT), and drives the inputs from an `initial` block, which
// runs once at time 0, top to bottom. `#10` waits 10 time units (ns here).
// None of this is synthesizable: it only exists in simulation.
//
// Predict before running: what will the console print for the one example
// vector below? And what do the outputs show *before* the first #10 elapses?
module tb_gates;
    logic a, b;
    logic y_and, y_or, y_xor, y_nand, y_nor, y_not_a;

    // `.*` connects every port to the signal with the same name.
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

        // TODO(5a): apply the other three input combinations. Try a `for` loop
        // over an `int i` from 0 to 3, splitting i into a and b.

        // TODO(5b): make the testbench self-checking. After each #10, compare
        // each output to the value you expect, e.g.
        //     if (y_and !== <expected>) begin $error("..."); errors++; end
        // Why `!==` and not `!=`? (Hint: what is (1'bx != 1'b0)?)

        if (errors == 0) $display("tb_gates: no errors detected (did you write any checks?)");
        else             $display("tb_gates: %0d error(s)", errors);
        $finish;
    end
endmodule
