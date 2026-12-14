# Current product workflow: recorded evidence

Reviewed December 14, 2026. This document describes the recorded LeanTrace
workspace. The [workflow video](https://leantrace.org/demo.html) and the
[engineering paper](https://leantrace.org/engineering.html#current-workspace)
provide the visual walkthrough and its technical scope.

## What the recording shows

| Stage | Observed result |
| --- | --- |
| Sources | 15 configured public sources, selected individually, with separate extraction and Silver intervals. This count does not mean 15 completed Silver publications. |
| Silver conversions | Explicit field conversions and timestamp normalization, with saved plan versions. Raw inputs remain separate. |
| Business rules | Saved contract versions, explicit activation and quarantine handling. |
| Published Silver | Real Vélib run `b20139ded3b44c28a5f7d33dfc17bc99`: 1,525 accepted rows, with a preview limited to 50. |
| Gold | 22 published business tables, including detailed records and summaries. A read-only query returns real Vélib availability data. |
| Monitoring | Actual execution identifiers, accepted and quarantined counts, and application notifications. |
| Database destinations | Automatic synchronization after successful Gold publication, with table name, run identifier, row count and outcome in the transfer journal. |
| Tableau | A live cloud connection displays `gold.noaa_alerts`: 13 fields and 668 rows in the captured snapshot. |
| Local database | Docker shows the separate PostgreSQL instance running, with local port 5433 forwarded to 5432. |

## Local and cloud

Cloud hosting is not restricted to one provider. PostgreSQL can be hosted locally
or on cloud infrastructure. MotherDuck is the cloud database used in the recorded
Tableau example. A cloud provider name is not a database connector: the selected
connector and credentials must match the actual destination. The recording does
not establish compatibility with every database product.

## Keep the evidence scopes separate

The public sandbox remains a standalone exercise with four synthetic machine
measurements: three accepted, one rejected and two Gold summaries. It does not
contain the framework UI or reproduce the real-source workload above.

The transfer journal is an audit of synchronizations, not proof of retained data
history. SMTP is not configured in the recorded workspace; no delivered-email
claim is made. Power BI is not demonstrated. The row counts are observations at
capture time. This recording is separate from the completed ingestion endurance
campaigns and does not extend their measured scope.
