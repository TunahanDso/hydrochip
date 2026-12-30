module tb;
 reg clk=0, reset=1, stage=0, commit=0, rollback=0;
 reg [49:0] cfg, words[0:1];
 reg [2:0] x;
 wire [1:0] y;
 wire rejected;
 fabric dut(clk,reset,stage,commit,rollback,cfg,x,y,rejected);
 task tick; begin #1;clk=1;#1;clk=0;#1;end endtask
 task verify(input integer n);
 integer i;
 begin
 for(i=0;i<8;i=i+1) begin
   x=i; #1;
   if(y!==((i&1)+((i>>1)&1)+(n==3 ? ((i>>2)&1):0))) $fatal(1,"sum mismatch");
 end
 end endtask
 initial begin
   $readmemh("experiments/generated/p1.hex",words);
   tick; reset=0; cfg=words[0]; stage=1; tick; stage=0;
   commit=1; tick; commit=0; verify(3);
   cfg=words[1]; stage=1; tick; stage=0; verify(3);
   commit=1; tick; commit=0; verify(2);
   rollback=1; tick; rollback=0; verify(3);
   cfg=7; stage=1; tick; if(!rejected) $fatal(1,"forward edge");
   stage=0; commit=1; tick; if(!rejected) $fatal(1,"stale commit");
   verify(3); $display("PASS: adder, staging, pair, rollback, rejection"); $finish;
 end
endmodule
