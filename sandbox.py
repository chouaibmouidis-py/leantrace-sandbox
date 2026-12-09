"""Run the standalone synthetic measurement pipeline."""

import argparse
import hashlib
import json
from pathlib import Path

import duckdb

EXPECTED_HEADER = ["machine_id", "measured_at", "temperature_c"]
EXPECTED_COLUMNS = {
    "machine_id": "VARCHAR",
    "measured_at": "TIMESTAMPTZ",
    "temperature_c": "DOUBLE",
}
MISSING_KEY = "machine_id IS NULL OR measured_at IS NULL"
INVALID_TEMPERATURE = "temperature_c IS NULL OR NOT isfinite(temperature_c)"


def _validate_header(payload: bytes) -> None:
    try:
        text = payload.decode("utf-8-sig")
    except UnicodeDecodeError as error:
        raise ValueError("Source is not valid UTF-8 text") from error
    lines = text.splitlines()
    first_line = lines[0] if lines else ""
    header = [part.strip() for part in first_line.split(",")]
    if header != EXPECTED_HEADER:
        raise ValueError(
            "Unexpected CSV header: expected "
            + ",".join(EXPECTED_HEADER)
            + "; received "
            + (first_line or "<empty file>")
        )


def _read_error(error: duckdb.Error) -> ValueError:
    lines = [line.strip() for line in str(error).splitlines() if line.strip()]
    detail = lines[0] if lines else "unreadable CSV content"
    for line in lines:
        if "Could not convert" in line:
            detail = line
            break
    else:
        for line in lines:
            if "Line:" in line:
                detail = line
                break
    return ValueError(f"Invalid CSV content: {detail}")


def run(source: Path, output: Path) -> dict[str, object]:
    payload = source.read_bytes()
    _validate_header(payload)
    output.mkdir(parents=True)
    raw = output / "raw.csv"
    raw.write_bytes(payload)

    with duckdb.connect() as connection:
        connection.execute("SET TimeZone = 'UTC'").fetchall()
        try:
            received = connection.read_csv(
                str(raw),
                header=True,
                columns=EXPECTED_COLUMNS,
            )
            received.create_view("measurements")
            received.fetchall()
        except duckdb.Error as error:
            raise _read_error(error) from error
        has_duplicate = connection.sql("""
            SELECT EXISTS (
                SELECT 1 FROM measurements
                WHERE NOT (machine_id IS NULL OR measured_at IS NULL)
                GROUP BY machine_id, measured_at HAVING COUNT(*) > 1
            )
        """).fetchall()[0][0]
        if has_duplicate:
            raise ValueError("Duplicate measurement key")

        accepted = connection.sql(f"""
            SELECT machine_id, measured_at, temperature_c FROM measurements
            WHERE NOT ({MISSING_KEY}) AND NOT ({INVALID_TEMPERATURE})
        """)
        rejected = connection.sql(f"""
            SELECT machine_id, measured_at, temperature_c,
                   CASE WHEN {MISSING_KEY} THEN 'missing_key'
                        ELSE 'invalid_temperature'
                   END AS rejection_reason
            FROM measurements
            WHERE ({MISSING_KEY}) OR ({INVALID_TEMPERATURE})
        """)
        accepted_count = accepted.count("*").fetchall()[0][0]
        rejected_count = rejected.count("*").fetchall()[0][0]
        if accepted_count == 0:
            raise ValueError(
                "No accepted measurement rows; refusing to publish an empty Gold result"
            )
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
            "accepted_rows": accepted_count,
            "rejected_rows": rejected_count,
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
