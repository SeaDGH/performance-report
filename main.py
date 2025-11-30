#!/usr/bin/env python3
import argparse
import sys
from pathlib import Path

from utils.io import read_csv_files
from reports import ReportFactory

def parse_args(argv=None):
    parser = argparse.ArgumentParser(description="Generate reports from CSV files")
    parser.add_argument("--files", nargs='+', required=True)
    parser.add_argument("--report", required=True)
    return parser.parse_args(argv)

def main(argv=None):
    args = parse_args(argv)
    paths = [Path(p) for p in args.files]
    for p in paths:
        if not p.exists():
            print(f"Error: file not found: {p}", file=sys.stderr)
            return 2

    try:
        rows = read_csv_files(paths)
    except Exception as exc:
        print(f"Error reading files: {exc}", file=sys.stderr)
        return 3

    factory = ReportFactory()
    try:
        report = factory.create(args.report)
    except KeyError:
        print(f"Unknown report: {args.report}", file=sys.stderr)
        return 4

    result = report.run(rows)
    report.print(result)
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
