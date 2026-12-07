"""Run the standalone synthetic measurement pipeline."""

import argparse
import hashlib
import json
from pathlib import Path

import duckdb


def run(source: Path, output: Path) -> dict[str, object]:
    payload = source.read_bytes()
    output.mkdir(parents=True)
    raw = output / "raw.csv"
    raw.write_bytes(payload)

    with duckdb.connect() as connection:
        connection.execute("SET TimeZone = 'UTC'").fetchall()
        received = connection.read_csv(
            str(raw),
            header=True,
            columns={
                "machine_id": "VARCHAR",
                "measured_at": "TIMESTAMPTZ",
                "temperature_c": "DOUBLE",
            },
        )
        received.create_view("measurements")
        has_duplicate = connection.sql("""
            SELECT EXISTS (
                SELECT 1 FROM measurements
                WHERE machine_id IS NOT NULL AND measured_at IS NOT NULL
                GROUP BY machine_id, measured_at HAVING COUNT(*) > 1
            )
        """).fetchall()[0][0]
        if has_duplicate:
            raise ValueError("Duplicate measurement key")

        accepted = connection.sql("""
            SELECT * FROM measurements
            WHERE machine_id IS NOT NULL AND measured_at IS NOT NULL
        """)
        rejected = connection.sql("""
            SELECT * FROM measurements
            WHERE machine_id IS NULL OR measured_at IS NULL
        """)
        accepted.write_parquet(str(output / "silver.parquet"))
        rejected.write_parquet(str(output / "rejected.parquet"))
        silver = connection.read_parquet(str(output / "silver.parquet"))
        silver.create_view("silver")
        connection.sql("""
            SELECT machine_id, count(*) AS measurement_count,
                   avg(temperature_c) AS average_temperature_c,
                   max(temperature_c) AS maximum_temperature_c
            FROM silver GROUP BY machine_id ORDER BY machine_id
        """).write_csv(str(output / "gold.csv"), header=True)
        manifest = {
            "raw_sha256": hashlib.sha256(payload).hexdigest(),
            "accepted_rows": accepted.count("*").fetchall()[0][0],
            "rejected_rows": rejected.count("*").fetchall()[0][0],
        }
    (output / "manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n", encoding="utf-8"
    )
    return manifest


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=Path("fixtures/measurements.csv"))
    parser.add_argument("--output", type=Path, default=Path("output"))
    args = parser.parse_args()
    try:
        manifest = run(args.source, args.output)
    except (OSError, ValueError, duckdb.Error) as error:
        parser.exit(1, f"Sandbox failed: {error}\n")
    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    main()
