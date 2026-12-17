# Current LeanTrace workflow

Reviewed December 17, 2026. This document links the hosted platform's operating
journey and verified results to the runnable exercise in this repository.

## Start with the complete customer journey

[Getting started with LeanTrace](https://leantrace.org/getting-started.html)
covers workspace access, source configuration, separate collection and Silver
schedules, quality checks, facts and dimensions, automatic Gold publication,
destination transfers and BI results. The
[illustrated user guide](https://leantrace.org/user-guide.html) supplies the steps
and actual interface captures, including account management and email setup.

## Business-model walkthrough

The [sales and logistics video](https://youtu.be/WBc_L89uNyo) follows 4 facts,
9 dimensions and 23 relationships. The model includes orders, customers,
products, sites, warehouses, stores, deliveries, stock movements and inventory.
Its saved schedule publishes Gold automatically. BI results cover more than
700,000 business records; displayed groups matched independent destination
queries, with no duplicate dimension keys or orphan relationships detected.

The [joined-sale view](https://leantrace.org/user-guide.html#trace-joined-business-rows)
shows each sale, its customer and product alongside the distinct SHA-256
fingerprints of their contributing Gold files. Each fingerprint was checked
against the published file, manifest and destination publication record.
Records from the same file share its fingerprint. The report query, filters
and publication identifiers establish the context of a particular result.

## CRM connection and qualification

The [CRM guide](https://leantrace.org/user-guide.html#connect-a-crm) shows the
source form, authentication references, pagination, sample reading, column/key
review, enabled schedules and published Gold results in seven actual captures.
The same collection, validation, quarantine and provenance workflow applies.

The live API qualification processed 2,500 records across companies, contacts
and opportunities. Source schedules performed Raw reception and Silver processing;
the Gold schedule published three tables. Both fact-to-company relationships
had zero orphan records. A Gold join returned all 1,000 opportunities.

[Read the verified CRM scope](https://leantrace.org/verified-behavior.html#crm-qualification).

## Collection, publication and BI

Each source has separate extraction and Silver intervals. Gold models and
single-table transformations have their own publication schedules. A destination
transfer follows successful publication when enabled. Gold publication remains
independent of transfers, BI readers and notification delivery.

Published Gold datasets can be transferred to the configured cloud destination
or local Linux server. BI uses its own read access to that destination.
[Follow the destination steps](https://leantrace.org/user-guide.html#connect-a-destination-and-bi).

The [earlier public-data recording](https://leantrace.org/demo.html) remains
available alongside the business-model walkthrough. The
[two-trial report](ingestion-endurance.md) documents the separate 66-hour
collection and approximately 36-hour end-to-end campaigns.

## Resource management update - December 14, 2026

LeanTrace reads Gold inputs in controlled batches and coordinates transfers with
collection and calculation through the workload's resource budget. Transfers
wait for available capacity and release their reservation when finished, including
after failure. Current-state and history transfers follow the same budget rules.

[Read the engineering update](https://leantrace.org/engineering.html#resource-management).

## Current release verification

The December 17 local release verification completed with **1,269 passing tests,
zero failures and zero skipped tests**. This includes all five real SQL
qualification scenarios covering publication history and scheduled fact/dimension
publication, transfer and read-only result checks. The CI type, lint and formatting
checks also passed. This is a functional release check, distinct from the two
endurance campaigns.

## Run the included exercise

This repository runs four machine measurements through a standalone quality
exercise: three accepted, one quarantined and two published Gold summaries.
Its commands and expected results are in the [README](../README.md).
The [test toolkit](testing.md) reproduces the exercise's checks. The hosted
platform's private implementation is separate from this example.
