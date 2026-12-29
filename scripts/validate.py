import argparse
import csv
import sys
from pathlib import Path

EXPECTED_FIELDS = [
    "run_id",
    "stage",
    "status",
    "duration_seconds",
    "version",
]


def validate(path):
    errors = []
    seen_ids = set()

    try:
        with path.open("r", newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)

            if reader.fieldnames != EXPECTED_FIELDS:
                return [
                    "Header mismatch. Expected: "
                    + ", ".join(EXPECTED_FIELDS)
                ]

            row_count = 0

            for line_number, row in enumerate(reader, start=2):
                row_count += 1

                for field in EXPECTED_FIELDS:
                    value = (row.get(field) or "").strip()
                    if not value:
                        errors.append(
                            f"Line {line_number}: {field} is empty"
                        )

                run_id = (row.get("run_id") or "").strip()
                if run_id:
                    if run_id in seen_ids:
                        errors.append(
                            f"Line {line_number}: duplicate run_id {run_id}"
                        )
                    seen_ids.add(run_id)

                duration = (row.get("duration_seconds") or "").strip()
                try:
                    if float(duration) < 0:
                        errors.append(
                            f"Line {line_number}: duration_seconds is negative"
                        )
                except ValueError:
                    errors.append(
                        f"Line {line_number}: duration_seconds is not numeric"
                    )

            if row_count == 0:
                errors.append("Input has a header but contains no data rows")

    except FileNotFoundError:
        errors.append(f"File not found: {path}")
    except OSError as error:
        errors.append(f"Could not read file: {error}")

    return errors


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    args = parser.parse_args()

    path = Path(args.input)
    errors = validate(path)

    if errors:
        print("FAIL")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"PASS: {path} passed validation")
    return 0


if __name__ == "__main__":
    sys.exit(main())