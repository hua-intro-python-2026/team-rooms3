"""Load and save the team's records in data/records.csv."""
import csv

NUMBER_FIELDS = ["start", "end"]


def load_records(path):
    """Return the records in the CSV file at path; skip rows whose numbers cannot be converted."""
    ...