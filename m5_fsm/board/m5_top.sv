// Board wrapper for module 5: traffic lights on the two RGB LEDs.
//   LED16 = north-south light, LED17 = east-west light
//   BTNC  = pedestrian button (held), LED[0] = walk
//   SW[7:0] = RGB LED brightness (PWM duty); try 8'h10
//   1 tick per second: green 5 s, yellow 2 s, all-red 1 s
module m5_top (
    input  logic        CLK100MHZ,
    input  logic        CPU_RESETN,
    input  logic        BTNC,
    input  logic [7:0]  SW,
    output logic [0:0]  LED,
    output logic        LED16_R, LED16_G, LED16_B,
    output logic        LED17_R, LED17_G, LED17_B
);
    logic clk, rst;
    assign clk = CLK100MHZ;
    assign rst = ~CPU_RESETN;   // replace with your module-4 reset synchronizer

    logic tick_1hz;
    strobe_gen #(.DIV(100_000_000)) u_tick (.clk, .rst, .tick(tick_1hz));

    logic ped_level, ped_press;
    button_pipeline #(.STABLE_CYCLES(1_000_000)) u_ped (
        .clk, .rst, .btn_async(BTNC), .bypass(1'b0), .level(ped_level), .press(ped_press)
    );

    logic [2:0] ns_rgb, ew_rgb;
    traffic_light #(.GREEN_TICKS(5), .YELLOW_TICKS(2), .ALL_RED_TICKS(1)) u_tl (
        .clk, .rst, .tick(tick_1hz), .ped(ped_level), .ns_rgb, .ew_rgb, .walk(LED[0])
    );

    logic dim;
    pwm #(.WIDTH(8)) u_pwm (.clk, .rst, .duty(SW[7:0]), .out(dim));

    assign {LED16_R, LED16_G, LED16_B} = ns_rgb & {3{dim}};
    assign {LED17_R, LED17_G, LED17_B} = ew_rgb & {3{dim}};

    logic unused_press;
    assign unused_press = ped_press;
endmodule
