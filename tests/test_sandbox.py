import csv
import hashlib
import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

import duckdb

from sandbox import run

FIXTURE = Path(__file__).resolve().parents[1] / "fixtures" / "measurements.csv"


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
                    rejected.project("machine_id, temperature_c").fetchall(),
                    [(None, 99.0)],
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
            self.assertEqual(rows, [("press-01", 2, 22.0, 24.0), ("press-02", 1, 18.0, 18.0)])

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
