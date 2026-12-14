#!/usr/bin/env python3
"""
Generate test SQL, JSON, and CSV fixture files for MonteWeb.

Usage:
    python generate_monteweb_fixtures.py
    python generate_monteweb_fixtures.py --rows 2500 --out ./monteweb_test_fixtures
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import random
from datetime import datetime, timedelta, timezone


def sql_quote(value: str | int | float | bool | None) -> str:
    if value is None:
        return "NULL"
    if isinstance(value, bool):
        return "1" if value else "0"
    if isinstance(value, (int, float)):
        return str(value)
    escaped = str(value).replace("'", "''")
    return f"'{escaped}'"


def build_records(num_rows: int, seed: int = 42) -> list[dict]:
    rng = random.Random(seed)
    nodes = ["alpha-node", "beta-node", "gamma-node", "delta-node"]
    statuses = ["active", "standby", "degraded", "maintenance"]
    notes_pool = [
        "Nominal telemetry check",
        "Contains comma, quote 'single', and newline\nline2",
        "High latency spike observed",
        None,
        "Synced via local peer mesh",
    ]

    base_time = datetime(2026, 12, 1, 0, 0, 0, tzinfo=timezone.utc)
    records: list[dict] = []

    for row_id in range(1, num_rows + 1):
        ts = (base_time + timedelta(minutes=row_id * 5)).strftime("%Y-%m-%d %H:%M:%S")
        latency_ms = None if row_id % 19 == 0 else round(rng.uniform(1.2, 148.9), 2)
        active_flag = 1 if row_id % 5 != 0 else 0
        records.append(
            {
                "id": row_id,
                "node_name": rng.choice(nodes),
                "status": rng.choice(statuses),
                "latency_ms": latency_ms,
                "is_active": active_flag,
                "recorded_at": ts,
                "notes": rng.choice(notes_pool),
            }
        )

    return records


def write_sql_fixture(path: str, records: list[dict], batch_size: int = 500) -> None:
    cols = ["id", "node_name", "status", "latency_ms", "is_active", "recorded_at", "notes"]
    col_list = ", ".join(f"`{c}`" for c in cols)

    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("-- MonteWeb Test SQL Fixture\n")
        f.write("DROP TABLE IF EXISTS `telemetry_events`;\n")
        f.write(
            "CREATE TABLE `telemetry_events` (\n"
            "  `id` INTEGER NOT NULL PRIMARY KEY,\n"
            "  `node_name` TEXT NOT NULL,\n"
            "  `status` TEXT,\n"
            "  `latency_ms` REAL,\n"
            "  `is_active` BOOLEAN,\n"
            "  `recorded_at` DATETIME,\n"
            "  `notes` TEXT\n"
            ");\n\n"
        )

        for start in range(0, len(records), batch_size):
            chunk = records[start : start + batch_size]
            f.write(f"INSERT INTO `telemetry_events` ({col_list}) VALUES\n")
            value_lines = []
            for r in chunk:
                vals = ", ".join(sql_quote(r[c]) for c in cols)
                value_lines.append(f"  ({vals})")
            f.write(",\n".join(value_lines) + ";\n\n")


def write_json_fixture(path: str, records: list[dict]) -> None:
    # MonteWeb JSON import supports either a top-level list of row objects
    # or a { "tables": { ... } } object. Top-level array creates a table
    # matching the filename stem.
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(records, f, indent=2)


def write_csv_fixture(path: str, records: list[dict]) -> None:
    cols = ["id", "node_name", "status", "latency_ms", "is_active", "recorded_at", "notes"]
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=cols)
        writer.writeheader()
        for r in records:
            writer.writerow({k: ("" if v is None else v) for k, v in r.items()})


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate SQL, JSON, and CSV test files for MonteWeb.")
    parser.add_argument("--rows", type=int, default=1200, help="Number of rows to generate (default: 1200)")
    parser.add_argument("--batch-size", type=int, default=500, help="Rows per INSERT statement in .sql (default: 500)")
    parser.add_argument("--out", type=str, default="./monteweb_fixtures", help="Output directory (default: ./monteweb_fixtures)")
    args = parser.parse_args()

    os.makedirs(args.out, exist_ok=True)
    records = build_records(args.rows)

    sql_path = os.path.join(args.out, "telemetry_events.sql")
    json_path = os.path.join(args.out, "telemetry_json_batch.json")
    csv_path = os.path.join(args.out, "telemetry_csv_batch.csv")

    write_sql_fixture(sql_path, records, batch_size=args.batch_size)
    write_json_fixture(json_path, records)
    write_csv_fixture(csv_path, records)

    print(f"Generated {len(records)} rows in '{args.out}':")
    print(f"  - {sql_path}")
    print(f"  - {json_path}")
    print(f"  - {csv_path}")


if __name__ == "__main__":
    main()