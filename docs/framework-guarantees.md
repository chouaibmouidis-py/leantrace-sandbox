# LeanTrace framework guarantees

The baseline tables below describe behavior verified as of December 9, 2026.
The [current workflow evidence](current-workflow.md), reviewed December 14,
adds the recorded UI, database synchronization and real Tableau cloud access.
Those product observations are separate from the earlier endurance campaigns.
Framework claims are based on automated tests with controlled inputs and, where
stated, trials with a real service. The public sandbox lets readers reproduce
selected data-quality checks on synthetic data.

## Ingestion and recovery

| Capability | Verified behavior |
| --- | --- |
| Raw integrity | Files acquired through the tested file and HTTP flows retain the source bytes. The recorded byte count and SHA-256 make those bytes verifiable. An interrupted reception preserves an existing destination. |
| Publication and retry | Identical content can reuse an existing destination. Different content at that destination requires explicit replacement. Tested replacement failures preserve the previous file. |
| Stream segments | A completed segment can be published while the source is still active. An open segment can close when its deadline is reached during a pause in delivery. |
| Source connectors | Local files, HTTP, PostgreSQL, S3 and SFTP feed the same Raw-to-Silver workflow. PostgreSQL extraction preserves typed columns. For connection-backed sources with editable extraction settings, a change requires a fresh Raw snapshot for the current configuration. |
| Kafka delivery | Raw publication precedes offset confirmation. A replay with identical bytes reuses the existing Raw file. Conflicting bytes at the same position preserve the original and leave the conflicting delivery unconfirmed. The adapter checks that the broker confirmed the expected topic, partition and next offset. |
| Kafka secure connection | The secure consumer requires SASL over TLS and verifies the certificate chain and broker hostname. Profiles reference credentials supplied at runtime. Missing required credentials or TLS files prevent client creation. A local Apache Kafka trial accepted valid SASL/PLAIN credentials and rejected an untrusted CA, a mismatched hostname and an incorrect password. |
| Kafka starting position | An unavailable committed position produces an error by default. The operator can explicitly allow a restart from the earliest retained message. A bounded local Kafka trial also exercised Raw through Silver and Gold. |
| Capacity | The framework checks admission against the selected budget, releases reservations after tested failures and prioritizes waiting compute over new ingestion. The displayed figures are reservations. |

## Resource management - December 14, 2026

| Capability | Verified behavior |
| --- | --- |
| Gold input scans | Reusable scanners read up to 8,192 rows per batch without batch/file read-ahead or parallel Arrow reads. Tests preserve SQL results and self-joins. |
| Transfer admission | Local and cloud operations reserve capacity within the selected profile, wait while capacity is occupied and release reservations after failure. |
| Adapter budgets | MotherDuck derives its engine limit from the reservation. PostgreSQL checks decoded export batch sizes. Current and history exports receive the same allowance. |
| Publication independence | Scheduled Gold publication queues destination work separately; BI tools read published data through their destination. |

The December 14 framework suite completed with 1,135 passing tests; four
PostgreSQL integration tests require their external database configuration.
See the [current workflow update](current-workflow.md#resource-management-update---december-14-2026).

## Data quality and publication

| Capability | Verified behavior |
| --- | --- |
| Typed readers | JSON, CSV and Parquet feed the shared Silver workflow with typed batches. Configured JSON timestamp fields can be normalized to UTC. A Silver run can read an explicit ordered set of Raw files without modifying them. |
| Primary-key checks | Missing primary keys block Silver by default. An explicit retry can exclude those rows and retain them separately. Duplicate primary keys block publication. |
| Foreign-key checks | Configured relationships are checked against the referenced data. Invalid relationships can block a Silver run before publication. |
| Versioned key settings | Admins can change and export saved key rules. Invalid edits and attempts to save over a newer version preserve the active configuration. |
| Silver provenance | A completed run records its Raw inputs. Silver verifies published Parquet fingerprints when a run is loaded. A run without its manifest is rejected. |
| Gold snapshots | An admin configures Gold publication from verified Silver, explicitly or on a saved schedule. In tested publication failures, the last successful snapshot remains available. An alteration to a published Gold file is detected even if the file size stays the same. |
| Gold queries | Consumers can filter, aggregate and join published Gold tables with SQL. Tests verify rejection of writes and access to unpublished sources, plus limits on result rows, response size and execution time. |

## Workspace and operations

| Capability | Verified behavior |
| --- | --- |
| Workspace roles | The local test workspace gives admins access to Silver and configuration. Consumers can save and run Gold queries. Access-control tests cover anonymous requests and attempts to use consumer credentials for admin actions. |
| Initial setup | The selected capacity profile persists across a restart. The workspace can start before a configured local Raw file exists and reports the missing input when Silver is requested. |
| Logs and retention | Logs record failures and support rotation. Cleanup tests verify that active logs and files outside the configured retention scope are preserved. |
| Reproducible checks | The framework's locked environment and test commands have been exercised locally on macOS and Linux. GitHub Actions runs the public sandbox suite for this repository. |

## Verification limits

- Reservation and batch limits describe the quantities controlled by the
  framework. Peak memory, throughput and cost depend on the workload and
  deployment environment.
- Kafka evidence covers bounded runs and replay. Continuous operation and
  power-loss recovery still require validation. SCRAM and client certificates
  have configuration-test coverage. Their end-to-end handshakes and credential
  rotation still require validation.
- Role separation is verified with local test identities. Production identity
  providers and deployment hardening require their own checks.

## Reproduce selected checks

The sandbox's synthetic sample verifies exact Raw bytes and fingerprint,
accepted and rejected row counts, and the Gold result. It also exercises
duplicate-key failure, header and value validation, rejection reasons, refusal
to publish an empty Gold result, and preservation of an existing output
directory. Follow the [test toolkit](testing.md) to run the checks.

See the [local framework benchmark](performance.md) for measured performance under a defined workload.

## December 8–9 ingestion endurance evidence

The [ingestion endurance report](ingestion-endurance.md) adds measured HTTP Raw
integrity and synthetic Kafka adapter checks across GitHub Actions, AWS and
macOS. Its scope is narrower than the full framework capabilities above.
