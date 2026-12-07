# LeanTrace sandbox

Run a small, standalone data quality exercise on synthetic machine measurements.
The sandbox illustrates observable Raw, Silver and Gold results using its own
example code and configuration.

[LeanTrace framework guarantees](docs/framework-guarantees.md) documents the
behaviors verified in the framework and which checks you can reproduce here.

[Local framework benchmark](docs/performance.md) reports the observed times,
throughput and peak memory for two synthetic CSV volumes.

## Run it locally

With uv 0.13.0 installed, run these commands from the repository root.

```sh
uv python install
uv run --locked python sandbox.py
uv run --locked python -m unittest discover -s tests -v
```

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

The tests also check that a duplicate measurement key stops the run before Gold
is written, and that a second run cannot overwrite an existing output directory.
See the [testing guide](docs/testing.md) for individual commands.
