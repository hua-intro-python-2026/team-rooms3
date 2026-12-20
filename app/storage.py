"""Load and save the team's records in data/records.csv."""
import csv

NUMBER_FIELDS = ["start", "end"]


def load_records(path):
    """Return the records in the CSV file at path; skip rows whose numbers cannot be converted."""
    records = []
    with open(path, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            try:
                for field in NUMBER_FIELDS:
                    row[field] = int(row[field])
            except ValueError:
                continue
            records.append(row)
    return records