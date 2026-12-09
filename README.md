# LeanTrace sandbox

Run a small, standalone data quality exercise on synthetic machine measurements.
The sandbox illustrates observable Raw, Silver and Gold results using its own
example code and configuration.

[Watch the LeanTrace product walkthrough](https://youtu.be/TbRIWUgPMa0)
to see the admin workspace, run logs and Gold SQL queries. Then use the sandbox
below to reproduce selected data quality checks locally.

## Quick start

With uv 0.13.0 installed, run these commands in a terminal.

```sh
git clone https://github.com/chouaibmouidis-py/leantrace-sandbox.git
cd leantrace-sandbox
uv run --locked python sandbox.py
```

**Expected result:** 3 accepted measurements, 1 rejected measurement with a
missing machine ID, and 2 machine summaries in `output/gold.csv`.

The initial setup downloads Python and DuckDB if needed. The sandbox itself
runs locally without a cloud account, credentials, or a database server.
For another run, choose a new directory with `--output output/next`.

## Inspect the results

| File | What to verify |
| --- | --- |
| `output/raw.csv` | The original bytes of the synthetic fixture |
| `output/silver.parquet` | Three rows with a present measurement key |
| `output/rejected.parquet` | One row with a missing machine ID |
| `output/gold.csv` | Aggregates computed from the three accepted rows |
| `output/manifest.json` | The Raw SHA-256 and the accepted and rejected counts |

| Machine | Measurements | Average °C | Maximum °C |
| --- | ---: | ---: | ---: |
| press-01 | 2 | 22 | 24 |
| press-02 | 1 | 18 | 18 |

## Reproduce the checks

```sh
uv run --locked python -m unittest discover -s tests -v
```

The suite checks Raw integrity, the Silver and Gold results, duplicate-key
failure before Gold publication, and protection against overwriting an existing
output directory. See the [testing guide](docs/testing.md) for individual commands,
the [framework guarantees](docs/framework-guarantees.md) for the wider
verification scope, and the [local benchmark](docs/performance.md) for measured
performance on two synthetic CSV volumes.

## Measured ingestion endurance

Read the [December 8–9 endurance report](docs/ingestion-endurance.md) for the
22-hour GitHub Actions campaign and the separate AWS and local observations.
The report distinguishes verified results, the NASA timeout, checkpoint
handovers and the incomplete local run.

The [engineering paper on the LeanTrace website](https://leantrace.org/engineering.html)
provides a navigable presentation of the protocol and results.
