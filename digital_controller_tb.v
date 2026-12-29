
`timescale 1ns/1ps

module digital_controller_tb;

    reg reset;
    reg enable;
    reg input_a;
    reg input_b;

    wire y;

    integer i;
    integer passed;
    integer failed;
    reg expected;

    digital_controller dut (
        .reset(reset),
        .enable(enable),
        .input_a(input_a),
        .input_b(input_b),
        .y(y)
    );

    initial begin
        passed = 0;
        failed = 0;

        $display("======================================");
        $display(" DIGITAL CONTROLLER TESTBENCH");
        $display("======================================");

        for (i = 0; i < 16; i = i + 1) begin

            {reset, enable, input_a, input_b} = i[3:0];

            #10;

            expected = (~reset) & enable & input_a & input_b;

            if (y === expected) begin
                $display("PASS: reset=%b enable=%b A=%b B=%b Y=%b",
                         reset, enable, input_a, input_b, y);
                passed = passed + 1;
            end
            else begin
                $display("FAIL: reset=%b enable=%b A=%b B=%b Y=%b Expected=%b",
                         reset, enable, input_a, input_b, y, expected);
                failed = failed + 1;
            end
        end

        $display("--------------------------------------");
        $display("Total tests : 16");
        $display("Passed      : %0d", passed);
        $display("Failed      : %0d", failed);
        $display("--------------------------------------");

        $finish;
    end

endmodule
