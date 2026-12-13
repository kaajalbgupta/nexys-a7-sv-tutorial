// Board top: the module 2 calculator, with a register that remembers the
// last result.  make bit M=m3 B=calc
//
// In m2, the LEDs go dark as soon as you let go of the button: the design
// is purely combinational, so it can only show what the inputs say right
// now. Here a reg_en (task 1) holds the result instead:
//   - while any of the five buttons is held, the register loads the
//     calculator's output on every clock edge
//   - when no button is held, it keeps its value, so the LEDs stay lit
//   - CPU_RESETN (the red button) clears it to 0
// SW[15:8] = A, SW[7:0] = B, and the buttons are as in m2's B=calc.
module m3_calc (
    input  logic        CLK100MHZ,
    input  logic        CPU_RESETN,
    input  logic [15:0] SW,
    input  logic        BTNC,
    input  logic        BTNU,
    input  logic        BTND,
    input  logic        BTNL,
    input  logic        BTNR,
    output logic [15:0] LED
);
    logic clk, rst;
    assign clk = CLK100MHZ;
    // CPU_RESETN and the buttons are asynchronous to clk (module 4 revisits this).
    assign rst = ~CPU_RESETN;

    logic [15:0] live;   // the calculator's output right now (0 with no button held)
    m2_calc u_calc (.SW, .BTNC, .BTNU, .BTND, .BTNL, .BTNR, .LED(live));

    // TODO(task 6): instantiate your reg_en (WIDTH 16) so that LED shows the
    // last result, following the rules in the header. Delete the placeholder
    // block below.
    // ---- placeholder: replace this block with your design ----
    assign LED = '0;
    logic unused_inputs;
    assign unused_inputs = &{1'b0, clk, rst, live};
    // ---- end placeholder ----
endmodule
