module test_data #(
    parameter WIDTH=20384, 
    parameter DEPTH=2, 
    parameter INIT_F="test.txt",
    ADDRW=$clog2(DEPTH)
    ) (
    input [ADDRW-1:0] addr,
    output   [WIDTH-1:0] data
    );

    reg [WIDTH-1:0] memory [DEPTH-1:0];

    initial begin
            $display("Creating rom_async from init file '%s'.", INIT_F);
            $readmemh(INIT_F, memory);
    end

    always_comb data = memory[addr];
endmodule