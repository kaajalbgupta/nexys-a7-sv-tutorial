// leading_one: leading-one detector (LOD).
//   pos = 1 + the index of the highest-numbered bit of `bits` that is 1
//   pos = 0 when no bit of `bits` is 1
//   e.g. WIDTH=16: bits = 16'h0001 -> pos = 1, bits = 16'h8001 -> pos = 16
//
// SELECTOR picks one of four implementations, chosen with generate-if:
//   "CASE"         a `priority case (1'b1)` with one item per bit
//   "UNIQUE_CASE"  the same with `unique case`: tells synthesis that at most
//                  one bit of `bits` is ever 1 (one-hot). Is it?
//   "DOWN_FOR"     a for loop from the top bit down, stopping at the first 1
//   "UP_FOR"       a for loop from bit 0 up, with no break
// The two case versions only need to handle WIDTH = 16. The loop versions
// must work for any WIDTH (use $high/$low or WIDTH, not 15).
module leading_one #(
    parameter int    WIDTH    = 16,
    parameter string SELECTOR = "DOWN_FOR"
) (
    input  logic [WIDTH-1:0]           bits,
    output logic [$clog2(WIDTH+1)-1:0] pos
);
    generate
        if (SELECTOR == "CASE") begin : g_case
            always_comb begin 
                priority case (1'b1)
                    bits[15]: pos = 5'd16;
                    bits[14]: pos = 5'd15;
                    bits[13]: pos = 5'd14;
                    bits[12]: pos = 5'd13;
                    bits[11]: pos = 5'd12;
                    bits[10]: pos = 5'd11;
                    bits[9]:  pos = 5'd10;
                    bits[8]:  pos = 5'd9;
                    bits[7]:  pos = 5'd8;
                    bits[6]:  pos = 5'd7;
                    bits[5]:  pos = 5'd6;
                    bits[4]:  pos = 5'd5;
                    bits[3]:  pos = 5'd4;
                    bits[2]:  pos = 5'd3;
                    bits[1]:  pos = 5'd2;
                    bits[0]:  pos = 5'd1;
                    default: pos = '0;
                endcase
            end
        end else if (SELECTOR == "UNIQUE_CASE") begin : g_unique_case
           // only handles one-hot vectors and all-zero vectors, since it is [unique]
            always_comb begin 
                unique case (1'b1)
                    bits[15]: pos = 5'd16;
                    bits[14]: pos = 5'd15;
                    bits[13]: pos = 5'd14;
                    bits[12]: pos = 5'd13;
                    bits[11]: pos = 5'd12;
                    bits[10]: pos = 5'd11;
                    bits[9]:  pos = 5'd10;
                    bits[8]:  pos = 5'd9;
                    bits[7]:  pos = 5'd8;
                    bits[6]:  pos = 5'd7;
                    bits[5]:  pos = 5'd6;
                    bits[4]:  pos = 5'd5;
                    bits[3]:  pos = 5'd4;
                    bits[2]:  pos = 5'd3;
                    bits[1]:  pos = 5'd2;
                    bits[0]:  pos = 5'd1;
                    default: pos = '0;
                endcase
            end
        end else if (SELECTOR == "DOWN_FOR") begin : g_down_for
            always_comb begin 
                for (int i = 15; i >= 0; i--) begin  
                    if (bits[i] == 1'b1) begin
                        pos = i + 1;
                        break;
                    end else pos = 1'b0;
                end
            end
        end else if (SELECTOR == "UP_FOR") begin : g_up_for
            always_comb begin 
                pos = 1'b0;
                for (int i = 0; i < 16; i++) begin
                    if (bits[i] == 1'b1) begin
                        pos = i + 1;
                    end
                end
            end
        end else begin : g_bad_selector
            $error("leading_one: unknown SELECTOR \"%s\"", SELECTOR);
        end
    endgenerate
endmodule
