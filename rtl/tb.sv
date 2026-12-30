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
 integer fd, count, valid, k;
 reg [7:0] lo, hi, last_lo, last_hi;
 initial begin
   $readmemh("experiments/generated/p1.hex",words);
   tick; reset=0; cfg=words[0]; stage=1; tick; stage=0;
   commit=1; tick; commit=0; verify(3);
   cfg=words[1]; stage=1; tick; stage=0; verify(3);
   commit=1; tick; commit=0; verify(2);
   rollback=1; tick; rollback=0; verify(3);
   cfg=7; stage=1; tick; if(!rejected) $fatal(1,"forward edge");
   stage=0; commit=1; tick; if(!rejected) $fatal(1,"stale commit");
   verify(3);
   rollback=1; tick; rollback=0;
   if(!rejected) $fatal(1,"double rollback");
   verify(3);
   fd=$fopen("vectors.txt","r");
   if(!fd) $fatal(1,"missing vectors.txt");
   count=0; last_lo=150; last_hi=232;
   while($fscanf(fd,"%h %d %h %h",cfg,valid,lo,hi)==4) begin
     stage=1; tick; stage=0;
     if(rejected !== !valid) $fatal(1,"stage %d",count);
     commit=1; tick; commit=0;
     if(rejected !== !valid) $fatal(1,"commit %d",count);
     if(valid) begin last_lo=lo; last_hi=hi; end
     for(k=0;k<8;k=k+1) begin
       x=k; #1;
       if(y!=={last_hi[k],last_lo[k]}) $fatal(1,"vector %d input %d",count,k);
     end
     count=count+1;
   end
   $fclose(fd);
   if(count!=300) $fatal(1,"vector count");
   $display("PASS: 300 configurations x 8 inputs");
   $display("PASS: adder, staging, pair, rollback, rejection"); $finish;
 end
endmodule
