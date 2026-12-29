
module digital_controller (
    input wire reset,
    input wire enable,
    input wire input_a,
    input wire input_b,
    output wire y
);

    // Active-high reset forces output to 0
    assign y = (~reset) & enable & input_a & input_b;

endmodule
