// Generated from an exhaustively verified P0 witness; not adaptive RTL.
module p0_discovered_xor(input wire a, input wire b, output wire y);
    wire n0;
    assign n0 = ~(a & b);
    wire n1;
    assign n1 = ~(a & n0);
    wire n2;
    assign n2 = ~(b & n0);
    wire n3;
    assign n3 = ~(n1 & n2);
    assign y = n3;
endmodule
