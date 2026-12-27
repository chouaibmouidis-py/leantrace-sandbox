# LeanTrace sandbox

**Preserve the input. Inspect the checks. Verify the result.**

Run a standalone Raw → Silver → Gold exercise on your own machine. Inspect the
original file, accepted records, quarantined records and published summaries.
The included dataset contains four machine measurements.

[Run the exercise](#quick-start) ·
[Explore LeanTrace](https://leantrace.org/solution.html) ·
[Follow the illustrated user guide](https://leantrace.org/user-guide.html)

## Quick start

Install uv 0.13.0, then run:

```sh
git clone https://github.com/chouaibmouidis-py/leantrace-sandbox.git
cd leantrace-sandbox
uv run --locked python sandbox.py
```

**Expected result:** 3 accepted measurements, 1 quarantined measurement with a
missing machine ID, and 2 machine summaries in `output/gold.csv`.

The exercise runs locally without a cloud account, credentials or a database
server. The first setup installs its runtime dependency. For another execution,
choose a new output directory with `--output output/next`.

## Inspect the results

| File | What to inspect |
| --- | --- |
| `output/raw.csv` | The original input bytes |
| `output/silver.parquet` | Three accepted measurements with complete keys and finite temperatures |
| `output/rejected.parquet` | The rejected measurement and its `rejection_reason` |
| `output/gold.csv` | Two summaries computed from accepted records |
| `output/manifest.json` | The Raw SHA-256 fingerprint and accepted/rejected counts |

| Machine | Measurements | Average °C | Maximum °C |
| --- | ---: | ---: | ---: |
| press-01 | 2 | 22 | 24 |
| press-02 | 1 | 18 | 18 |

The record key is the pair `machine_id` and `measured_at`. The manifest's
fingerprint identifies the Raw file's bytes.

## Input rules

- The header must be exactly `machine_id,measured_at,temperature_c`.
- A missing machine ID or timestamp sends the record to `rejected.parquet`
  with `rejection_reason = missing_key`.
- A missing or non-finite temperature sends the record to quarantine with
  `rejection_reason = invalid_temperature`.
- Non-numeric temperatures, invalid timestamps and repeated complete keys stop
  this exercise before Gold publication.
- Empty inputs, header-only inputs and inputs with no accepted records fail
  before Gold publication.

The header is checked before the output directory is created. After header
validation, Raw is preserved before value and key checks. A failure at those
later stages leaves the input available for inspection. Existing output
folders are protected against overwriting.

## Reproduce the checks

```sh
uv run --locked python -m unittest discover -s tests -v
```

The suite checks exact Raw bytes and fingerprint, accepted and rejected records,
Gold summaries, validation failures and output protection. See the
[test toolkit](docs/testing.md) for focused commands.

## Continue with the hosted platform

LeanTrace serves organizations of any size, including large enterprises. Each deployment is defined by its sources, processing capacity, access requirements and contractual service commitments.

LeanTrace hosts and operates the complete platform, including maintenance and
updates. Your data stays on your cloud or Linux server. Administrators connect
sources, configure cleaning, standardization, normalization, conversions and
business rules in Silver, build facts and dimensions, and enable processing and
publication schedules. BI reads the configured cloud destination or local Linux
server independently of Gold publication.

### Each business need has its data

In the hosted workspace, consumers access the data layers their administrator
authorizes.

| Data layer | Business need |
| --- | --- |
| **Raw** | Original received data for exploration, data science and model training. |
| **Silver** | Cleaned, standardized and normalized data for analysis, data science and machine learning. |
| **Gold** | Business datasets, facts and dimensions for analysts, business teams, SQL and BI. |

The administrator chooses which layers each consumer can read: **Raw, Silver, Gold, or a combination**. Access can be granted for **24, 48 or 72 hours, or without expiration**, and changed or revoked at any time. Source configuration, data preparation and publication remain administrator actions.

The business need determines the data layer. The administrator decides the access.

| Your next step | Guide |
| --- | --- |
| Follow the complete customer journey | [Getting started with LeanTrace](https://leantrace.org/getting-started.html) |
| Connect a CRM through its API | [Illustrated CRM connection](https://leantrace.org/user-guide.html#connect-a-crm) |
| Build facts and dimensions | [Business-model guide](https://leantrace.org/user-guide.html#build-a-business-model) |
| Inspect the files behind a BI result | [Joined-sale provenance](https://leantrace.org/user-guide.html#trace-joined-business-rows) |
| Watch the platform and its results | [Product demonstrations](https://leantrace.org/demo.html) |
| Review the measured results | [Engineering paper](https://leantrace.org/engineering.html) |
| Compare subscriptions | [Plans and services](docs/hosted-plans.md) |

CRM collection supports bearer-token or OAuth authentication, configured
pagination and scheduled Raw → Silver → Gold processing. The
[live CRM qualification](https://leantrace.org/verified-behavior.html#crm-qualification)
verified companies, contacts and opportunities with their relationships.

The runnable repository contains this measurement exercise. The hosted workspace,
CRM connections and business-model designer are documented in the links above;
the framework implementation remains private.

## Verified product workflows

- **66-hour ingestion endurance:** a separate collection trial.
- **Approximately 36-hour end-to-end qualification:** 15 configured sources,
  22 published Gold tables and 41,533 files verified with zero integrity errors.
- **Sales and logistics:** 4 facts, 9 dimensions and 23 relationships, automatic
  publication and verified BI results across more than 700,000 business records.
- **CRM:** 2,500 records across three source objects, scheduled processing,
  three Gold tables and two relationships with zero orphan records.

Read the [current workflow](docs/current-workflow.md),
[verified platform behavior](docs/framework-guarantees.md) and
[two-trial report](docs/ingestion-endurance.md) for the corresponding evidence.

Hosted plans start at **$2,000/month**, excluding taxes.
[View pricing](https://leantrace.org/pricing.html) or
[discuss your workflow](https://leantrace.org/contact.html).
