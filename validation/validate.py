"""Validate the current master, annual files, and website data copy."""
import csv
from collections import Counter
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MASTER = ROOT / "data" / "coles_county_marriages_1831_1850_master.csv"

def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        rows = list(reader)
        return reader.fieldnames, rows

def main():
    _, rows = read_csv(MASTER)
    assert len(rows) == len({r["RECORD_ID"] for r in rows}), "Duplicate record IDs"
    for row in rows:
        parsed = date.fromisoformat(row["MARRIAGE_DATE_NORMALIZED"])
        assert parsed.year == int(row["YEAR"]), row["RECORD_ID"]
    for year in range(1831, 1851):
        keys, annual = read_csv(ROOT / "data" / "annual" / f"ccm_{year}.csv")
        expected = [r for r in rows if r["YEAR"] == str(year)]
        assert Counter(tuple(r[k] for k in keys) for r in annual) == Counter(
            tuple(r[k] for k in keys) for r in expected
        ), f"Annual file differs from master: {year}"
    assert MASTER.read_bytes() == (ROOT / "docs" / "data" / "marriages.csv").read_bytes()
    print(f"Validated {len(rows):,} entries, 20 annual files, and website copy.")

if __name__ == "__main__":
    main()
