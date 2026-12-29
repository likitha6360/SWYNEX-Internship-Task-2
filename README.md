# SWYNEX Technologies - Task 2
## Digital Controller Implementation Using Verilog

### 1. Project Overview
This project implements a small synthesizable digital controller using Verilog HDL. The design uses reset, enable, input_a, and input_b signals to generate an output.

### 2. Tools Used
- Operating System: Windows 10
- HDL: Verilog
- Simulator: Icarus Verilog 12.0
- Programming Language: Python
- Editor: Notepad / Visual Studio Code

### 3. Project Structure
- input/ - Original practice CSV and supplied templates
- src/ - Verilog design source
- testbench/ - Verilog testbench
- output/ - Compiled simulation and validation results
- validation/ - Python input validation script and test data
- screenshots/ - Simulation and validation evidence
- documentation/ - Project documentation

### 4. Design Logic
The controller uses the following Boolean expression:

Y = (~reset) & enable & input_a & input_b

Reset is active HIGH. When reset is 1, output Y is 0. When reset is 0, output Y becomes 1 only if enable, input_a, and input_b are all 1.

### 5. Implementation
The synthesizable Verilog module is saved in:
src/digital_controller.v

The testbench is saved in:
testbench/digital_controller_tb.v

The testbench checks all 16 possible combinations of the four binary input signals.

### 6. Simulation Results
- Total test cases: 16
- Passed: 16
- Failed: 0

The simulation verified the expected output for all input combinations.

### 7. Validation Results
Three validation scenarios were performed:

1. Normal input: Valid practice CSV containing 16 records was accepted.
2. Missing or empty input: Empty CSV was rejected.
3. Constraint violation: Non-binary input value 2 was rejected.

All three validation scenarios produced the expected behavior.

Detailed results are available in output/validation-results.csv.

### 8. Execution Instructions
Compile the Verilog design and testbench:

iverilog -o output/controller_test src/digital_controller.v testbench/digital_controller_tb.v

Run the simulation:

vvp output/controller_test

Run normal input validation:

python validation/validation_input.py input/practice-data.csv

Run empty input validation:

python validation/validation_input.py validation/empty_input.csv

Run constraint violation validation:

python validation/validation_input.py validation/constraint_violation.csv

### 9. Assumptions and Limitations
- All input signals are single-bit binary values.
- Reset is active HIGH.
- The design is combinational and does not use a clock.
- The Python validation script checks CSV structure, binary input constraints, and expected output.
- The project uses synthetic practice data.
- This project demonstrates functional simulation and input validation; physical synthesis and hardware implementation are not included.

### 10. Conclusion
The digital controller was successfully implemented using synthesizable Verilog. All 16 simulation test cases passed, and all three input validation scenarios behaved as expected.