# Local framework benchmark

This baseline measures LeanTrace from local CSV ingestion through Silver
validation, Gold publication and one Gold query. The measurements come from
runs of the full framework. The public sandbox provides a separate synthetic
exercise for checking data behavior.

## Workload and method

- Intel Mac on macOS Ventura 13.7.8, DuckDB 2.0.1, 16 GiB capacity profile.
- Two-column synthetic CSV with a missing primary key in one row out of twenty.
  Gold contains a single aggregate row.
- Three sequential runs per volume, each in a fresh process with fresh files.
  The operating system's file cache was left unmanaged.
- Timing starts at Raw ingestion and ends after the Gold query. It includes
  setup between stages. Fixture generation and result verification are outside
  the timing window.
- Every run verified the Raw fingerprint, all accepted and rejected Silver
  rows, the exact Gold result and the release of reserved capacity.

## Observed results

Stage times and throughput are medians. Peak RSS is the highest observed
resident memory of a benchmark process through the Gold query.

| Input rows | Raw | Silver | Gold publish | Gold query | Total median (range) | Rows/s | Peak RSS |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 10,000 | 1.3 ms | 72.8 ms | 49.0 ms | 40.2 ms | 166 ms (162–183) | 60,071 | 89.6 MiB |
| 1,000,000 | 57.7 ms | 499.1 ms | 106.4 ms | 39.9 ms | 704 ms (684–1,154) | 1,420,673 | 123.6 MiB |

At one million input rows, final published files totaled 13,483,358 bytes
in Raw, 11,120,747 bytes in Silver and 1,694 bytes in Gold. These totals
include published metadata and exclude temporary writes.

Silver took the most time on this workload. The million-row runs ranged from
684 to 1,154 ms end to end, so the median is best read alongside that spread.
Three runs give an initial baseline. Concurrent workloads, wider records,
remote sources and larger Gold outputs require separate measurements.
