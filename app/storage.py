"""Load and save the team's records in data/records.csv."""
import csv


def save_records(records, path):
    """Write the header and one row per record to path; return how many records were written."""
    fieldnames = ["room", "day", "start", "end"]
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for record in records:
            writer.writerow(record)
    return len(records)
