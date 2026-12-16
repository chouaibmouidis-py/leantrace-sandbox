# Current product workflow: recorded evidence

Reviewed December 16, 2026. This document describes the recorded LeanTrace
workspace. The [workflow video](https://leantrace.org/demo.html) and the
[engineering paper](https://leantrace.org/engineering.html#pipeline-trial)
provide the visual walkthrough and its technical scope.

## Latest business-model walkthrough

The [latest video](https://youtu.be/WBc_L89uNyo) follows a synthetic enterprise
sales and logistics model: 4 facts, 9 dimensions and 23 relationships. The saved
model publishes automatically on a 60-second schedule. Tableau displays 24,822
order lines, 28,009 shipment lines, 87,027 stock movements and 570,000 daily
inventory records. Each displayed group matched an independent destination query;
key and relationship checks found no duplicate dimension keys or orphan references.

The video traces the order-line count to its Gold publication ID and file SHA-256.
The [illustrated guide](https://leantrace.org/user-guide.html#trace-joined-business-rows)
also shows four sales joined to their customers and products. Twelve evidence rows
identify the three contributing Gold tables and their distinct file fingerprints.
Each hash matched the actual Gold file, manifest and destination publication record.
The repeated amount supplies context for each contributor; it is not an extra sale.
Records from the same file share its fingerprint.

Gold publication stays independent of transfers and BI readers. Destinations can
be hosted in your cloud or on your local Linux server. This functional walkthrough
is separate from the two endurance campaigns and from the runnable sandbox.

## Earlier public-data recording

| Stage | Observed result |
| --- | --- |
| Sources | 15 configured public sources, selected individually, with separate extraction and Silver intervals. This count does not mean 15 completed Silver publications. |
| Silver conversions | Explicit field conversions and timestamp normalization, with saved plan versions. Raw inputs remain separate. |
| Business rules | Saved contract versions, explicit activation and quarantine handling. |
| Published Silver | Real Vélib run `b20139ded3b44c28a5f7d33dfc17bc99`: 1,525 accepted rows, with a preview limited to 50. |
| Gold | 22 published business tables, including detailed records and summaries. A read-only query returns real Vélib availability data. |
| Monitoring | Actual execution identifiers, accepted and quarantined counts, and application notifications. |
| Database destinations | Automatic synchronization after successful Gold publication, with table name, run identifier, row count and outcome in the transfer journal. |
| BI | A live cloud connection displays `gold.noaa_alerts`: 13 fields and 668 rows in the captured snapshot. |
| Local database | The recording shows a separate local destination. |

## Local and cloud

Published Gold datasets can be sent to a destination hosted locally or in the
cloud. Select the connection settings and credentials that match your destination.
BI readers access published results independently of processing.

## Runnable sandbox

The public sandbox remains a standalone exercise with four synthetic machine
measurements: three accepted, one rejected and two Gold summaries. It does not
contain the framework UI or reproduce the real-source workload above.

The transfer journal records destination operations and run identifiers. The
recording's row counts describe its captured snapshots. The completed cloud
workloads are documented in the [two-trial report](ingestion-endurance.md).

## Resource management update - December 14, 2026

Gold publication and SQL queries use reusable input readers with at most 8,192
rows per input batch, no batch or file read-ahead and no parallel input reads.
Filtering, aggregation and joins retain their existing results.

Destination connection checks and transfers reserve the smaller of the profile's
per-treatment allowance and 25% of its shared budget. Requests wait for capacity
and return their reservation after success or failure. Waiting destination
requests are serialized before taking a reservation. Transfers share admission
with ingestion, leaving the 75% compute share available under the existing rules.

Destination transfers apply memory limits derived from their reservation. Export
batches are read sequentially and checked against the reserved allowance. Current-state and
history transfers apply the same allowance. Scheduled Gold publication remains
independent of transfer execution, and BI tools read the destination separately.

The framework verification run completed with **1,135 passing tests**. Four
database integration tests require a configured external database. Checks cover
real SQL results, reusable scans, capacity admission, waiting, failure cleanup and
current/history memory settings. These mechanisms belong to the framework; the
sandbox remains the standalone synthetic exercise described in its quick start.

Read the [engineering update](https://leantrace.org/engineering.html#resource-management).
