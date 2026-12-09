import csv
import hashlib
import json
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

import duckdb

from sandbox import run

PROJECT_ROOT = Path(__file__).resolve().parents[1]
FIXTURE = PROJECT_ROOT / "fixtures" / "measurements.csv"
HEADER = "machine_id,measured_at,temperature_c\n"


class SandboxTest(unittest.TestCase):
    def test_preserves_raw_publishes_silver_and_queries_gold(self):
        with TemporaryDirectory() as directory:
            output = Path(directory) / "run"
            manifest = run(FIXTURE, output)

            fixture_bytes = FIXTURE.read_bytes()
            self.assertEqual((output / "raw.csv").read_bytes(), fixture_bytes)
            self.assertEqual(
                manifest,
                {
                    "raw_sha256": hashlib.sha256(fixture_bytes).hexdigest(),
                    "accepted_rows": 3,
                    "rejected_rows": 1,
                },
            )
            self.assertEqual(
                json.loads((output / "manifest.json").read_text()), manifest
            )
            with duckdb.connect() as connection:
                rejected = connection.read_parquet(str(output / "rejected.parquet"))
                self.assertEqual(
                    rejected.project(
                        "machine_id, temperature_c, rejection_reason"
                    ).fetchall(),
                    [(None, 99.0, "missing_key")],
                )
            with (output / "gold.csv").open(newline="") as file:
                rows = [
                    (
                        row["machine_id"],
                        int(row["measurement_count"]),
                        float(row["average_temperature_c"]),
                        float(row["maximum_temperature_c"]),
                    )
                    for row in csv.DictReader(file)
                ]
            self.assertEqual(
                rows, [("press-01", 2, 22.0, 24.0), ("press-02", 1, 18.0, 18.0)]
            )

    def test_duplicate_key_stops_before_gold(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "duplicate.csv"
            lines = FIXTURE.read_text(encoding="utf-8").splitlines()
            source.write_text("\n".join([*lines, lines[1]]) + "\n", encoding="utf-8")
            output = root / "run"

            with self.assertRaisesRegex(ValueError, "Duplicate measurement key"):
                run(source, output)
            self.assertTrue((output / "raw.csv").is_file())
            self.assertFalse((output / "gold.csv").exists())

    def test_existing_output_is_preserved(self):
        with TemporaryDirectory() as directory:
            output = Path(directory) / "run"
            run(FIXTURE, output)
            previous = (output / "manifest.json").read_bytes()

            with self.assertRaises(FileExistsError):
                run(FIXTURE, output)
            self.assertEqual((output / "manifest.json").read_bytes(), previous)

    def test_rejects_unexpected_header_before_writing_raw(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "wrong-header.csv"
            source.write_text(
                "id,ts,temp\npress-01,2026-01-01T10:00:00Z,20.0\n",
                encoding="utf-8",
            )
            output = root / "run"

            with self.assertRaisesRegex(ValueError, "Unexpected CSV header"):
                run(source, output)
            self.assertFalse(output.exists())

    def test_rejects_reordered_header(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "reordered.csv"
            source.write_text(
                "measured_at,machine_id,temperature_c\n"
                "2026-01-01T10:00:00Z,press-01,20.0\n",
                encoding="utf-8",
            )
            output = root / "run"

            with self.assertRaisesRegex(ValueError, "Unexpected CSV header"):
                run(source, output)

    def test_rejects_empty_file(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "empty.csv"
            source.write_bytes(b"")
            output = root / "run"

            with self.assertRaisesRegex(ValueError, "Unexpected CSV header"):
                run(source, output)

    def test_rejects_header_only_input(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "header-only.csv"
            source.write_text(HEADER, encoding="utf-8")
            output = root / "run"

            with self.assertRaisesRegex(
                ValueError, "No accepted measurement rows"
            ):
                run(source, output)
            self.assertTrue((output / "raw.csv").is_file())
            self.assertFalse((output / "gold.csv").exists())

    def test_rejects_null_and_non_finite_temperatures(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "non-finite.csv"
            source.write_text(
                HEADER
                + "press-01,2026-01-01T10:00:00Z,20.0\n"
                + "press-02,2026-01-01T10:01:00Z,NaN\n"
                + "press-03,2026-01-01T10:02:00Z,Infinity\n"
                + "press-04,2026-01-01T10:03:00Z,\n",
                encoding="utf-8",
            )
            output = root / "run"

            manifest = run(source, output)
            self.assertEqual(manifest["accepted_rows"], 1)
            self.assertEqual(manifest["rejected_rows"], 3)
            with duckdb.connect() as connection:
                rejected = connection.read_parquet(str(output / "rejected.parquet"))
                self.assertEqual(
                    rejected.project("machine_id, rejection_reason").fetchall(),
                    [
                        ("press-02", "invalid_temperature"),
                        ("press-03", "invalid_temperature"),
                        ("press-04", "invalid_temperature"),
                    ],
                )
            with (output / "gold.csv").open(newline="") as file:
                rows = list(csv.DictReader(file))
            self.assertEqual(len(rows), 1)
            self.assertEqual(rows[0]["machine_id"], "press-01")
            self.assertEqual(float(rows[0]["average_temperature_c"]), 20.0)

    def test_invalid_timestamp_fails_with_clear_message(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "bad-timestamp.csv"
            source.write_text(
                HEADER + "press-01,not-a-date,20.0\n", encoding="utf-8"
            )
            output = root / "run"

            with self.assertRaisesRegex(ValueError, "Invalid CSV content"):
                run(source, output)

    def test_non_numeric_temperature_fails_before_gold(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "bad-temperature.csv"
            payload = (HEADER + "press-01,2026-01-01T10:00:00Z,invalid\n").encode()
            source.write_bytes(payload)
            output = root / "run"

            with self.assertRaisesRegex(ValueError, "Invalid CSV content"):
                run(source, output)
            self.assertEqual((output / "raw.csv").read_bytes(), payload)
            self.assertFalse((output / "gold.csv").exists())

    def test_no_accepted_rows_refuses_gold(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "all-rejected.csv"
            payload = (HEADER + ",2026-01-01T10:00:00Z,20\n").encode()
            source.write_bytes(payload)
            output = root / "run"

            with self.assertRaisesRegex(ValueError, "No accepted measurement rows"):
                run(source, output)
            self.assertEqual((output / "raw.csv").read_bytes(), payload)
            self.assertFalse((output / "gold.csv").exists())

    def test_cli_exits_non_zero_on_rejected_input(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "wrong-header.csv"
            source.write_text("id,ts,temp\npress-01,2026-01-01T10:00:00Z,20.0\n")
            output = root / "run"

            result = subprocess.run(
                [
                    sys.executable,
                    str(PROJECT_ROOT / "sandbox.py"),
                    "--source",
                    str(source),
                    "--output",
                    str(output),
                ],
                cwd=PROJECT_ROOT,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(result.returncode, 1)
            self.assertIn("Sandbox failed: Unexpected CSV header", result.stderr)
            self.assertNotIn("Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()
