# LeanTrace sandbox

Run a small, standalone data quality exercise on synthetic machine measurements.
The sandbox illustrates observable Raw, Silver and Gold results using its own
example code and configuration.

This repository contains only the standalone example. It does not include the
LeanTrace framework source code, internal configuration or private documentation.

The [public sandbox page](https://leantrace.org/sandbox.html) explains what this
repository reproduces and what it leaves to the wider framework.

[Watch the current LeanTrace workflow](https://leantrace.org/demo.html)
to see a sales and logistics model with facts, dimensions, automatic Gold
publication and final Tableau results. The earlier public-data workflow remains
available on the same page. Read the
[recorded workflow scope](docs/current-workflow.md) for the observed counts and
the distinction between the framework and this standalone sandbox.

The latest recording uses synthetic enterprise data. The earlier workflow uses
public source data. This sandbox uses four synthetic machine measurements:
three accepted and one rejected.

## Hosted LeanTrace

LeanTrace hosts and operates the full platform. Plans start at **$2,000/month**
(USD, excluding taxes), including platform maintenance, updates and onboarding.
See [plans and included services](docs/hosted-plans.md) or the
[website pricing page](https://leantrace.org/pricing.html).
The standalone sandbox below remains free to run locally.

## CRM connection

The hosted platform connects CRM records through their HTTPS API with bearer-token
or OAuth authentication, pagination and scheduled Raw → Silver → Gold processing.
Follow the [CRM connection guide](https://leantrace.org/user-guide.html#connect-a-crm)
and the [live qualification](https://leantrace.org/verified-behavior.html#crm-qualification).

## Resource management update

Gold input reads now use controlled batches, and local and cloud transfers share
the framework's profile-based capacity accounting. Transfers wait for available
capacity and release their reservation after success or failure. Gold publication
remains independent of BI access. Read the [technical details and verification](docs/current-workflow.md#resource-management-update---december-14-2026).

## Quick start

With uv 0.13.0 installed, run these commands in a terminal.

```sh
git clone https://github.com/chouaibmouidis-py/leantrace-sandbox.git
cd leantrace-sandbox
uv run --locked python sandbox.py
```

**Expected result:** 3 accepted measurements, 1 rejected measurement with a
missing machine ID, and 2 machine summaries in `output/gold.csv`.

The initial setup downloads the required runtime dependencies if needed.
The sandbox itself runs locally without a cloud account, credentials, or a database server.
For another run, choose a new directory with `--output output/next`.

## Inspect the results

| File | What to verify |
| --- | --- |
| `output/raw.csv` | The original bytes of the synthetic fixture |
| `output/silver.parquet` | Three rows with a present measurement key and a finite temperature |
| `output/rejected.parquet` | One row with a missing machine ID and a `rejection_reason` column |
| `output/gold.csv` | Aggregates computed from the three accepted rows |
| `output/manifest.json` | The Raw SHA-256 and the accepted and rejected counts |

| Machine | Measurements | Average °C | Maximum °C |
| --- | ---: | ---: | ---: |
| press-01 | 2 | 22 | 24 |
| press-02 | 1 | 18 | 18 |

## Input rules

The sandbox checks the synthetic input before publishing anything:

- The header must be exactly `machine_id,measured_at,temperature_c`.
- A row with a missing machine ID or timestamp is retained in
  `rejected.parquet` with `rejection_reason = missing_key`.
- A row with a missing or non-finite (`NaN`, `Infinity`) temperature is
  retained with `rejection_reason = invalid_temperature`.
- A non-numeric temperature or an invalid timestamp fails the run with a clear
  message.
- A repeated complete key stops the run before Gold.
- An empty file, a header-only file, or a run with no accepted rows fails
  instead of publishing an empty Gold result.

The header is checked before creating the output directory. Once the header
is accepted, Raw is written before value and key checks, so failures at those
later stages leave the received bytes available for inspection. No Gold file
is published on failure.

## Reproduce the checks

```sh
uv run --locked python -m unittest discover -s tests -v
```

The suite checks Raw integrity, the Silver and Gold results, duplicate-key
failure before Gold publication, header and value validation, and protection
against overwriting an existing output directory. See the
[testing guide](docs/testing.md) for individual commands, the
[framework guarantees](docs/framework-guarantees.md) for the wider
verification scope, and the [two cloud trials](docs/ingestion-endurance.md) for
collection, processing, recovery and integrity results.

## Two cloud trials

The [current trial report](docs/ingestion-endurance.md) presents 66 hours of data
collection and the December 13–14 Raw → Silver → Gold workload. The latter
published 22 business tables, resumed after both memory stops and completed
integrity checks on 41,533 files with no errors detected.

Read the [engineering paper](https://leantrace.org/engineering.html) for the
configuration, results, recovery chronology and resource management improvements.
