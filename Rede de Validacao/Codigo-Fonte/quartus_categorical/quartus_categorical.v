module quartus_categorical(
input wire CLOCK_50,
output wire [17:0] LEDR,
output wire [3:0] y_pred,
output wire [3:0] counter_out,
output wire [31:0] x_test_out
);

// Input ports
// Output ports

wire [14111:0] x_test;
wire [14119:0] out_sig;
reg [3:0] counter;
wire CLOCK_SLOW;
reg [31:0] counterclk;


  mlp_predict mlp_predict_inst
(
	.clk(CLOCK_SLOW) ,	// input  clk_sig
	.x(x_test),	// input [4095:0] x_sig
	.out(out_sig) 	// output [4159:0] out_sig
);
 
 test_data test_data_inst
(
	.addr(counter),	// input  clk_sig
	.data(x_test)
);

 clock_divisor clock_divisor_inst
(
	.clock_in(CLOCK_50) ,	
	.clock_out(CLOCK_SLOW)
);
 

always @(posedge CLOCK_SLOW)
    begin
		  if(counter == 9) begin
		     counter = 0;
		  end
		else
		begin
        counter = counter + 1;
		end
    end
	 
assign y_pred = out_sig[14115:14112];
assign LEDR[17:14] = counter;
assign x_test_out = x_test[2780:2749];
assign LEDR[4:0] = out_sig[14115:14112];
endmodule

