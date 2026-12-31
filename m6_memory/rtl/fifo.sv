// fifo: synchronous first-in first-out queue with valid/ready on both sides.
//   in:    in_data is stored on a cycle where in_valid && in_ready
//   out:   the oldest word is removed on a cycle where out_valid && out_ready
//   in_ready  = 1 exactly when count < DEPTH
//   out_valid = 1 exactly when count > 0
//   out_data  = the oldest word, whenever out_valid = 1 (before it's removed)
//   count     = number of words stored, 0 to DEPTH
//   Storing and removing in the same cycle leaves count unchanged.
//   rst empties the queue.
module fifo #(
    parameter int WIDTH = 8,
    parameter int DEPTH = 16         // a power of 2, >= 2
) (
    input  logic                   clk,
    input  logic                   rst,
    input  logic [WIDTH-1:0]       in_data,
    input  logic                   in_valid,
    output logic                   in_ready,
    output logic [WIDTH-1:0]       out_data,
    output logic                   out_valid,
    input  logic                   out_ready,
    output logic [$clog2(DEPTH):0] count
);
    logic[WIDTH-1:0] queue [DEPTH];
    logic[$clog2(DEPTH)-1:0] head, tail;
    logic is_empty;

    always_ff @(posedge clk) begin 
        if (rst) begin 
            head <= 0;
            tail <= 0;
            is_empty <= 1;
        end else begin 
            logic [$clog2(DEPTH)-1:0] new_tail;
            if (in_valid & in_ready) begin 
                queue[tail] <= in_data;
                new_tail = tail + 1; 
                is_empty <= 0;
            end else new_tail = tail;
            tail <= new_tail;

            if (out_valid & out_ready) begin 
                logic[$clog2(DEPTH)-1:0] new_head;
                new_head = head + 1;
                head <= new_head;
                if (new_head == new_tail) is_empty <= 1;
            end
        end
    end


    assign out_data = queue[head];
    assign count = (is_empty ? 0 : (tail > head ? tail - head : (DEPTH - head + tail)));
    assign in_ready = count < DEPTH;
    assign out_valid = count > 0;
endmodule
