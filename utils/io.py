import csv

def read_csv_files(paths):
    rows = []
    for p in paths:
        with open(p, newline='', encoding='utf-8') as fh:
            reader = csv.DictReader(fh)
            rows.extend(reader)
    return rows
