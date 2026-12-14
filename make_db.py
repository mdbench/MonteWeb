#!/usr/bin/env python3
import sqlite3


def main():
    conn = sqlite3.connect("monteweb_test.db")
    cur = conn.cursor()

    cur.execute(
        "CREATE TABLE IF NOT EXISTS records ("
        "id INTEGER PRIMARY KEY, "
        "label TEXT, "
        "category TEXT, "
        "value REAL, "
        "active INTEGER)"
    )
    cur.execute(
        "CREATE TABLE IF NOT EXISTS telemetry ("
        "seq INTEGER PRIMARY KEY, "
        "node_name TEXT, "
        "metric_a INTEGER, "
        "metric_b REAL, "
        "status_code TEXT)"
    )

    cur.executemany(
        "INSERT OR REPLACE INTO records VALUES (?, ?, ?, ?, ?)",
        [
            (1, "Alpha Node", "sensor", 14.25, 1),
            (2, "Beta Relay", "network", 88.50, 1),
            (3, "Gamma Buffer", "storage", 512.00, 1),
            (4, "Delta Probe", "sensor", 3.75, 0),
            (5, "Epsilon Gate", "network", 104.10, 1),
        ],
    )
    cur.executemany(
        "INSERT OR REPLACE INTO telemetry VALUES (?, ?, ?, ?, ?)",
        [
            (100, "n01", 420, 0.991, "OK"),
            (101, "n01", 435, 0.987, "OK"),
            (102, "n02", 128, 0.999, "OK"),
            (103, "n03", 890, 0.812, "WARN"),
        ],
    )

    conn.commit()
    conn.close()
    print("Created monteweb_test.db successfully.")


if __name__ == "__main__":
    main()