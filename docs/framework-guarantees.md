# LeanTrace framework guarantees

Reviewed December 16, 2026. These tables describe the framework's verified
behavior. The [current workflow](current-workflow.md) covers the workspace and
resource management. The [two cloud trials](ingestion-endurance.md) cover collection,
processing, automatic recovery and stored-file integrity. The runnable sandbox
provides the synthetic data-quality exercise described in the README.

## Ingestion and recovery

| Capability | Verified behavior |
| --- | --- |
| Raw integrity | Files acquired through the tested file and HTTP flows retain the source bytes. The recorded byte count and SHA-256 make those bytes verifiable. An interrupted reception preserves an existing destination. |
| Publication and retry | Identical content can reuse an existing destination. Different content at that destination requires explicit replacement. Tested replacement failures preserve the previous file. |
| Stream segments | A completed segment can be published while the source is still active. An open segment can close when its deadline is reached during a pause in delivery. |
| Source connectors | CRM APIs, files, feeds, databases and remote storage feed the same Raw-to-Silver workflow. CRM connection supports bearer-token or OAuth credentials and same-origin next-link pagination; [connection guide](https://leantrace.org/user-guide.html#connect-a-crm). Database extraction preserves typed columns. For connection-backed sources with editable extraction settings, a change requires a fresh Raw snapshot for the current configuration. |
| Message stream delivery | Raw publication precedes offset confirmation. A replay with identical bytes reuses the existing Raw file. Conflicting bytes at the same position preserve the original and leave the conflicting delivery unconfirmed. The adapter checks that the broker confirmed the expected topic, partition and next offset. |
| Message stream secure connection | The secure consumer requires SASL over TLS and verifies the certificate chain and broker hostname. Profiles reference credentials supplied at runtime. Missing required credentials or TLS files prevent client creation. A local message broker trial accepted valid SASL/PLAIN credentials and rejected an untrusted CA, a mismatched hostname and an incorrect password. |
| Message stream starting position | An unavailable committed position produces an error by default. The operator can explicitly allow a restart from the earliest retained message. A bounded local message stream trial also exercised Raw through Silver and Gold. |
| Capacity | The framework checks admission against the selected budget, releases reservations after tested failures and prioritizes waiting compute over new ingestion. The displayed figures are reservations. |

## Resource management - December 14, 2026

| Capability | Verified behavior |
| --- | --- |
| Gold input scans | Reusable scanners read up to 8,192 rows per batch without batch/file read-ahead or parallel input reads. Tests preserve SQL results and self-joins. |
| Transfer admission | Local and cloud operations reserve capacity within the selected profile, wait while capacity is occupied and release reservations after failure. |
| Adapter budgets | Destination limits derive from the reservation, and decoded export batches are checked against their allowance. Current and history exports receive the same allowance. |
| Publication independence | Scheduled Gold publication queues destination work separately; BI tools read published data through their destination. |

The December 14 framework suite completed with 1,135 passing tests; four
database integration tests require their external database configuration.
See the [current workflow update](current-workflow.md#resource-management-update---december-14-2026).

## Data quality and publication

| Capability | Verified behavior |
| --- | --- |
| Typed readers | Structured files and columnar datasets feed the shared Silver workflow with typed batches. Configured JSON timestamp fields can be normalized to UTC. A Silver run can read an explicit ordered set of Raw files without modifying them. |
| Primary-key checks | Missing keys can be retained with rejection reasons through the configured Silver workflow. Later copies of a duplicate primary key are quarantined with their original record and reason, keeping the first accepted copy. |
| Foreign-key checks | Configured relationships are checked against the referenced data. Invalid relationships can block a Silver run before publication. |
| Versioned key settings | Admins can change and export saved key rules. Invalid edits and attempts to save over a newer version preserve the active configuration. |
| Silver provenance | A completed run records its Raw inputs. Silver verifies published dataset fingerprints when a run is loaded. A run without its manifest is rejected. |
| Gold snapshots | An admin configures automatic Gold publication from verified Silver on a saved schedule. In tested publication failures, the last successful snapshot remains available. An alteration to a published Gold file is detected even if the file size stays the same. |
| Gold queries | Consumers can filter, aggregate and join published Gold tables with SQL. Tests verify rejection of writes and access to unpublished sources, plus limits on result rows, response size and execution time. |

## Business model and BI evidence

The synthetic enterprise qualification covers 4 fact tables, 9 dimensions and 23
relationships with automatic 60-second model publication. The recorded BI results
match independent destination queries. A joined-sale evidence view shows each sale,
its customer and product, and three distinct Gold file fingerprints. Each hash was
verified against the published file, manifest and destination record. Fingerprints
identify files; records from the same file share them.

See the [current workflow](current-workflow.md#latest-business-model-walkthrough)
and the [illustrated guide](https://leantrace.org/user-guide.html#trace-joined-business-rows).
These checks belong to the full platform; the standalone sandbox retains its
four-measurement exercise.

## Workspace and operations

| Capability | Verified behavior |
| --- | --- |
| Workspace roles | The local test workspace gives admins access to Silver and configuration. Consumers can save and run Gold queries. Access-control tests cover anonymous requests and attempts to use consumer credentials for admin actions. |
| Initial setup | The selected capacity profile persists across a restart. The workspace can start before a configured local Raw file exists and reports the missing input when Silver is requested. |
| Logs and retention | Logs record failures and support rotation. Cleanup tests verify that active logs and files outside the configured retention scope are preserved. |
| Reproducible checks | The framework's locked environment and test commands have been exercised locally on macOS and Linux. GitHub Actions runs the public sandbox suite for this repository. |

## Reproduce selected checks

The sandbox's synthetic sample verifies exact Raw bytes and fingerprint,
accepted and rejected row counts, and the Gold result. It also exercises
duplicate-key failure, header and value validation, rejection reasons, refusal
to publish an empty Gold result, and preservation of an existing output
directory. Follow the [test toolkit](testing.md) to run the checks.

## Cloud trial results

The [two-trial report](ingestion-endurance.md) presents 66-hour collection and
the December 13–14 pipeline workload. Final pipeline verification checked
41,533 files and their provenance links, with no integrity errors detected.
