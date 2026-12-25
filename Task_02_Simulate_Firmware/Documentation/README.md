# SWYNEX Embedded Systems Internship

## Task 02 – Simulate Firmware

### 1. About This Project

This is my second task in the SWYNEX Embedded Systems Internship.

In this task, I created a simple firmware simulator using Python.

The simulator reads sensor values from a CSV file and compares them with their threshold values.

It shows whether the sensor value is above the threshold or not.

### 2. Files Used

- `practice-data.csv` – Original sample sensor data.
- `data-dictionary.csv` – Gives information about the data fields.
- `mock-input.json` – Contains sample sensor data in JSON format.
- `processed-data.csv` – Output file created in Task 01 and used as input for this task.
- `validation-template.csv` – Used to record test results.
- `firmware_simulator.py` – Python simulator code.
- `simulated-output.csv` – Contains the simulation results.

### 3. Tools Used

- Python
- Visual Studio Code
- CSV files
- Python CSV module

### 4. Firmware Simulation

I created four Python functions for the simulation.

1. `read_sensor()` – Takes a sensor value and returns the same value. It simulates reading data from a sensor.
2. `check_threshold()` – Compares the sensor value with the threshold.
3. `validate_sensor()` – Checks whether the sensor name is supported.
4. `validate_input()` – Checks whether the sensor value and threshold are empty or valid integers.

Threshold conditions:

- If value is greater than threshold, the result is `Above Threshold`.
- If value is less than or equal to threshold, the result is `Not Above Threshold`.

### 5. Input Data

The simulator reads `processed-data.csv` from the Task 01 Working_Files folder.

The input file contains:

- 24 records.
- 8 columns.
- Original sensor information and validation results.

The simulator uses the sensor name, value and threshold for processing.

### 6. Output Data

The simulator creates `simulated-output.csv` in the Working_Files folder.

The output contains:

- 24 records.
- 9 columns.
- All original columns are preserved.
- One additional column: `simulated_value`.

The `threshold_result` is recalculated by the simulator.

The original input file is not modified.

### 7. Testing

I tested the simulator using three test cases.

| Test ID | Test Case | Expected Result | Observed Result |
|---|---|---|---|
| T01 | Normal input | Not Above Threshold | Not Above Threshold |
| T02 | Missing input | INVALID INPUT | INVALID INPUT |
| T03 | Constraint violation | INVALID SENSOR | INVALID SENSOR |

All three test cases passed successfully.

### 8. Evidence

I saved screenshots in the Evidence folder.

- `TC01_normal_input.png`
- `TC02_missing_input.png`
- `TC03_invalid_sensor.png`
- `simulated_output.png`

The test results are saved in `Working_Files/validation-template.csv`.

### 9. Assumptions and Limitations

- This project uses sample sensor data.
- No actual hardware sensor is connected.
- `read_sensor()` returns the given value.
- The simulator uses a simple threshold comparison.
- Actual sensor working ranges are not provided.
- Sensor units are based on assumptions made in Task 01.
- This project is made for learning and testing purposes.

### 10. Conclusion

In this task, I learned how to simulate sensor readings using Python functions.

I also learned how to validate sensor inputs, compare sensor values with thresholds and generate a simulation output CSV file.

All three test cases passed successfully.