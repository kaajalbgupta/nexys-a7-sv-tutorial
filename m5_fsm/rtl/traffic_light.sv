// traffic_light: controller for a crossroads with a north-south (ns) and an
// east-west (ew) light. Colours are {r,g,b}:
//     RED = 3'b100   YELLOW = 3'b110   GREEN = 3'b010
//
// Sequence (durations in ticks; time only passes on cycles where tick = 1):
//   NS green,  EW red     GREEN_TICKS     <- state after reset
//   NS yellow, EW red     YELLOW_TICKS
//   both red              ALL_RED_TICKS
//   NS red,    EW green   GREEN_TICKS
//   NS red,    EW yellow  YELLOW_TICKS
//   both red              ALL_RED_TICKS
//   ... repeat.
//
// ns_rgb and ew_rgb are Moore outputs. walk is a Mealy output: 1 while both
// lights are red AND ped = 1.
module traffic_light #(
    parameter int GREEN_TICKS   = 5,
    parameter int YELLOW_TICKS  = 2,
    parameter int ALL_RED_TICKS = 1
) (
    input  logic       clk,
    input  logic       rst,
    input  logic       tick,     // 1-cycle clock enable
    input  logic       ped,      // pedestrian button level (debounced)
    output logic [2:0] ns_rgb,
    output logic [2:0] ew_rgb,
    output logic       walk
);
    parameter RED = 3'b100, YELLOW = 3'b110, GREEN = 3'b010;
    logic[5:0] prev_state, state, next_state;
    logic[2:0] num_ticks;

    always_comb begin 
        case (state)
            {GREEN, RED}: next_state = (tick & num_ticks >= GREEN_TICKS ? {YELLOW, RED} : {GREEN, RED});
            {YELLOW, RED} : next_state = (tick & num_ticks >= YELLOW_TICKS ? {RED, RED} : {YELLOW, RED});
            {RED, GREEN} : next_state = (tick & num_ticks >= GREEN_TICKS ? {RED, YELLOW} : {RED, GREEN});
            {RED, YELLOW} : next_state = (tick & num_ticks >= YELLOW_TICKS ? {RED, RED} : {RED, YELLOW});
            {RED, RED} : begin 
                logic[5:0] all_red_next_state;
                if (prev_state[5:3] == RED) all_red_next_state = {GREEN, RED};
                else if (prev_state[2:0] == RED) all_red_next_state = {RED, GREEN};
                next_state = (tick & num_ticks >= ALL_RED_TICKS ? all_red_next_state : {RED, RED});
            end
        endcase
    end

    always_ff @(posedge clk) begin
        if (rst) begin 
            state <= {GREEN, RED};
            num_ticks <= 1;
        end else begin 
            state <= next_state;
            if (next_state != state) begin 
                num_ticks <= 1; // if we have a new state, then reset the number of ticks
                prev_state <= state;
            end else if (tick) num_ticks <= num_ticks + 1;
        end
    end

    assign ns_rgb = state[5:3];
    assign ew_rgb = state[2:0];
    assign walk = (state == {RED, RED} & ped);
endmodule
