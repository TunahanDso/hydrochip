// Six topologically ordered slots. A slot can read only earlier signals.
// Host verifies spatial placement. This overlay implements logical routing.
module fabric(input wire clk, reset, stage, commit, rollback,
 input wire [49:0] config_in, input wire [2:0] x,
 output wire [1:0] y, output reg rejected);
 reg [49:0] active, shadow, previous;
 reg ready, saved;
 integer j;
 reg legal;
 always @* begin
   legal = config_in[45:42] <= 8 && config_in[49:46] <= 8;
   for(j=0;j<6;j=j+1)
     if(config_in[7*j+:3]>=3+j || config_in[7*j+3+:3]>=3+j) legal=0;
 end
 always @(posedge clk) begin
   rejected <= 0;
   if(reset) begin
     active<=0; previous<=0; shadow<=0; ready<=0; saved<=0;
   end else if(rollback) begin
     if(saved) active<=previous; else rejected<=1;
     saved<=0; ready<=0;
   end else if(stage) begin
     shadow<=config_in; ready<=legal; rejected<=!legal;
   end else if(commit) begin
     if(ready) begin previous<=active; active<=shadow; saved<=1; end
     else rejected<=1;
     ready<=0;
   end
 end
 wire [8:0] v;
 assign v[2:0]=x;
 for(genvar i=0;i<6;i=i+1) begin: tile
   wire [i+2:0] prior=v[i+2:0];
   wire a=prior[active[7*i+3+:3]];
   wire b=prior[active[7*i+:3]];
   assign v[i+3]=active[7*i+6] ? a^b : ~(a&b);
 end
 assign y={v[active[49:46]],v[active[45:42]]};
endmodule
