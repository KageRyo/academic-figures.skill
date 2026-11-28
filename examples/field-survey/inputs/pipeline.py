"""Fictional record pipeline for the academic-figures example. Version 0.3.1."""

import csv
from pathlib import Path

REQUIRED_FIELDS = ["site_id", "date", "species"]


def load(batch):
    with open(Path("data/raw") / f"{batch}.csv", newline="") as f:
        return list(csv.DictReader(f))


def has_required_fields(record):
    return all(record.get(field, "").strip() for field in REQUIRED_FIELDS)


def clean(record, species_codes):
    record = {key: value.strip() for key, value in record.items()}
    record["date"] = to_iso_date(record["date"])
    record["species"] = species_codes.get(record["species"], record["species"])
    return record


def to_iso_date(text):
    day, month, year = text.split("/")
    return f"{year}-{month.zfill(2)}-{day.zfill(2)}"


def write(path, records):
    if not records:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(records[0]))
        writer.writeheader()
        writer.writerows(records)


def run_batch(batch, species_codes):
    records = load(batch)
    passed = [r for r in records if has_required_fields(r)]
    failed = [r for r in records if not has_required_fields(r)]
    write(Path("data/missing") / f"{batch}.csv", failed)
    write(Path("data/clean") / f"{batch}.csv", [clean(r, species_codes) for r in passed])
    return {
        "batch": batch,
        "input_records": len(records),
        "complete_records": len(passed),
        "completeness_rate": round(len(passed) / len(records), 3),
    }


if __name__ == "__main__":
    codes = {"Little egret": "LIEG", "Grey heron": "GRHE"}
    rows = [run_batch(b, codes) for b in ["A", "B", "C", "D"]]
    write(Path("results/metrics.csv"), rows)
