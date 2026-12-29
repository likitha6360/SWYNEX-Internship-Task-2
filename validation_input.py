
import csv
import sys

required_columns = [
    "case_id", "reset", "enable",
    "input_a", "input_b", "expected_output"
]

binary_columns = [
    "reset", "enable", "input_a",
    "input_b", "expected_output"
]

def validate_csv(filename):
    try:
        with open(filename, "r", newline="") as file:
            reader = csv.DictReader(file)

            if not reader.fieldnames:
                print("FAIL: CSV file is empty.")
                return False

            missing_columns = [
                col for col in required_columns
                if col not in reader.fieldnames
            ]

            if missing_columns:
                print("FAIL: Missing columns:", missing_columns)
                return False

            rows = list(reader)

            if not rows:
                print("FAIL: CSV contains no data rows.")
                return False

            for row_number, row in enumerate(rows, start=2):
                for column in required_columns:
                    if not row.get(column) or not row[column].strip():
                        print(
                            f"FAIL: Missing value in {column}, "
                            f"row {row_number}"
                        )
                        return False

                for column in binary_columns:
                    if row[column].strip() not in ("0", "1"):
                        print(
                            f"FAIL: Invalid binary value "
                            f"{row[column]} in {column}, "
                            f"row {row_number}"
                        )
                        return False

                reset = int(row["reset"])
                enable = int(row["enable"])
                a = int(row["input_a"])
                b = int(row["input_b"])

                calculated = (1 - reset) & enable & a & b
                expected = int(row["expected_output"])

                if calculated != expected:
                    print(
                        f"FAIL: Output mismatch in row {row_number}. "
                        f"Expected {expected}, calculated {calculated}"
                    )
                    return False

            print(f"PASS: {filename} is valid.")
            print(f"Rows checked: {len(rows)}")
            return True

    except FileNotFoundError:
        print("FAIL: Input file not found.")
        return False

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python validate_input.py <csv_file>")
        sys.exit(1)

    if not validate_csv(sys.argv[1]):
        sys.exit(1)
