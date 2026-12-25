import csv

# Function 1: Simulated Sensor Reading
def read_sensor(value):
    return value


# Function 2: Threshold Comparison
def check_threshold(value, threshold):
    if value > threshold:
        return "Above Threshold"
    else:
        return "Not Above Threshold"


# Function 3: Sensor Validation
def validate_sensor(sensor):
    supported_sensors = ["temperature", "voltage", "current"]
    return sensor in supported_sensors


# Function 4: Input Validation
def validate_input(value, threshold):
    if value == "" or threshold == "":
        return False

    try:
        int(value)
        int(threshold)
        return True
    except ValueError:
        return False


# Input CSV file path
file_path = "Task_02_Simulate_Firmware/Working_Files/processed-data.csv"

# Output CSV file path
output_path = "Task_02_Simulate_Firmware/Working_Files/simulated-output.csv"


# Read CSV file
with open(file_path, "r", newline="") as file:
    reader = csv.DictReader(file)
    rows = list(reader)


# Check whether input file contains records
if not rows:
    print("Input file is empty.")

else:
    print("Total Records:", len(rows))
    print("First Record:", rows[0])

    # Create output columns
    output_fields = list(rows[0].keys())

    if "simulated_value" not in output_fields:
        output_fields.append("simulated_value")

    # Write simulation results
    with open(output_path, "w", newline="") as output_file:

        writer = csv.DictWriter(
            output_file,
            fieldnames=output_fields
        )

        writer.writeheader()

        for row in rows:

            sensor = row["sensor"]
            sensor_value = row["value"]
            threshold = row["threshold"]

            # Validate sensor and input
            sensor_valid = validate_sensor(sensor)
            input_valid = validate_input(sensor_value, threshold)

            if sensor_valid and input_valid:

                simulated_value = read_sensor(int(sensor_value))
                threshold_value = int(threshold)

                result = check_threshold(
                    simulated_value,
                    threshold_value
                )

                row["simulated_value"] = simulated_value
                row["threshold_result"] = result

            else:
                row["simulated_value"] = ""
                row["threshold_result"] = "Not Checked"

            writer.writerow(row)

            print("Sample ID:", row["sample_id"])
            print("Sensor:", sensor)
            print("Sensor Value:", row["simulated_value"])
            print("Threshold Result:", row["threshold_result"])
            print("-------------------")

    print("\nSimulation output saved successfully!")


# TEST CASE 01 - NORMAL INPUT
print("\n--- TEST CASE 01 ---")

sensor = "voltage"
sensor_value = "42"
threshold = "60"

if validate_sensor(sensor) and validate_input(sensor_value, threshold):
    result = check_threshold(
        read_sensor(int(sensor_value)),
        int(threshold)
    )
else:
    result = "INVALID INPUT"

expected = "Not Above Threshold"

print("Expected:", expected)
print("Observed:", result)

if result == expected:
    print("Test Result: PASS")
else:
    print("Test Result: FAIL")


# TEST CASE 02 - MISSING INPUT
print("\n--- TEST CASE 02 ---")

sensor_value = ""
threshold = "60"

if validate_input(sensor_value, threshold):
    observed = "VALID INPUT"
else:
    observed = "INVALID INPUT"

expected = "INVALID INPUT"

print("Expected:", expected)
print("Observed:", observed)

if observed == expected:
    print("Test Result: PASS")
else:
    print("Test Result: FAIL")


# TEST CASE 03 - CONSTRAINT VIOLATION
print("\n--- TEST CASE 03 ---")

sensor = "pressure"

if validate_sensor(sensor):
    observed = "VALID SENSOR"
else:
    observed = "INVALID SENSOR"

expected = "INVALID SENSOR"

print("Expected:", expected)
print("Observed:", observed)

if observed == expected:
    print("Test Result: PASS")
else:
    print("Test Result: FAIL")
