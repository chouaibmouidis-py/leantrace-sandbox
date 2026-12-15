# LeanTrace user guide

**First edition · 15 December 2026**

Turn incoming data into results your team can inspect. Connect a source, preserve
its original records, apply explicit quality rules and publish a Gold dataset.
This guide follows the hosted user workspace, from first sign-in to daily operation.

LeanTrace operates the platform and its processing resources. Your administrators
configure supported sources, business rules and publications. Consumers work with
published Gold data. The GitHub sandbox is a separate learning example, not the
hosted workspace or the framework source code.

## Find your task

1. [Join your workspace](#join-your-workspace)
2. [Navigate the platform](#navigate-the-platform)
3. [Connect a source](#connect-a-source)
4. [Schedule collection and Silver processing](#schedule-collection-and-silver-processing)
5. [Prepare formats and cleaning](#prepare-formats-and-cleaning)
6. [Define keys and relationships](#define-keys-and-relationships)
7. [Create and activate business rules](#create-and-activate-business-rules)
8. [Run Silver and review results](#run-silver-and-review-results)
9. [Publish Gold](#publish-gold)
10. [Query Gold as a consumer](#query-gold-as-a-consumer)
11. [Connect a destination and BI](#connect-a-destination-and-bi)
12. [Configure notifications and email](#configure-notifications-and-email)
13. [Manage accounts](#manage-accounts)
14. [Follow a result back to its inputs](#follow-a-result-back-to-its-inputs)
15. [Resolve common situations](#resolve-common-situations)
16. [Daily operating checklist](#daily-operating-checklist)

## Join your workspace

**Outcome:** access your organization's workspace with your own account and second factor.

1. Open the workspace address supplied by LeanTrace from an authorized company network.
2. Open your invitation email. The link is single-use and expires after 72 hours.
3. Choose and confirm your password. Use at least 12 characters; common passwords are refused.
4. Sign in with your email and password.
5. At first sign-in, scan the displayed QR code with an authenticator app, or enter
   the displayed key into that app. Enter its six-digit code and select **Confirm**.
6. Save the recovery codes when they appear, then select **I saved them, continue**.
   Each recovery code works once. They are displayed only at enrollment.

At later sign-ins, enter the authenticator code. If your phone is unavailable,
select **Use a recovery code**. Use **Sign out** when you finish.

A new invitation to the same email replaces the previous invitation link.
Ask your administrator for a replacement if your invitation has expired.
If an initial setup screen appears, contact LeanTrace to complete workspace provisioning.

## Navigate the platform

| Workspace area | Tool | Who uses it | What you accomplish |
| --- | --- | --- | --- |
| Sources | Connections & schedules | Administrator | Create source definitions and schedule collection |
| Silver | Data | Administrator | Browse accepted rows from published runs |
| Silver | Formats & cleaning | Administrator | Define explicit conversions and preview them |
| Silver | Business rules | Administrator | Preview, version and activate validation conditions |
| Silver | Keys & relationships | Administrator | Define record identity and references |
| Gold | Data & SQL | Administrator and consumer | Query published business datasets |
| Monitoring | Runs & notifications | Administrator | Execute Silver, publish Gold and review notifications |
| Administration | Notifications & email | Administrator | Configure recipients and SMTP |
| Administration | Destinations & BI | Administrator | Synchronize verified Gold to a database |
| Administration | Accounts | Administrator | Invite, unlock, reset two-factor access and delete accounts |

Consumers see the Gold workspace. An administrator sees the full customer workspace.
Capacity profiles and server provisioning are handled by LeanTrace.

Switching between workspace tools preserves the open tools' drafts and selections
in that browser session. Use each tool's save action to persist changes. Reloading
or signing out can lose unsaved work.

## Connect a source

**Open:** Sources → Connections & schedules.

**Outcome:** a source definition with explicit columns and connection settings.

1. In **Create a source**, enter an identifier and a recognizable label.
2. Select the source type and format.
3. Complete the connection fields for that type.
4. For JSON, set the **Records path** when records are nested; use the nested-name
   separator when flattening is needed. For CSV, check the delimiter.
5. Use **Read sample file** or **Fetch sample from URL**, as appropriate, to propose columns.
6. Review the proposed names and types. Correct them; select primary key columns
   and timestamp settings where appropriate. Add columns if needed.
7. Select **Preview**, inspect the result, then **Create source**.
8. Find the source under **Configured sources** and inspect its connection and schedule.

A sample helps configure the schema; it is not a completed ingestion run. The sample
is removed after reading. A created source is not edited through this creation form.
For a change to an existing source definition, contact LeanTrace.

### Connection checklist

| Type | Information needed |
| --- | --- |
| HTTPS | HTTPS URL, permitted headers, and optional response-size and timeout settings |
| PostgreSQL | Server-side connection-variable name, schema, table and rows per batch; extraction format is Parquet |
| S3 | Endpoint, region, bucket, object key and server-side credential-variable names |
| SFTP | Host, port, user, remote path, private-key-path variable and verified host-key fingerprint |
| Kafka | Brokers, topic, consumer group, SASL/TLS settings, secret-variable names and extraction bounds |

For secret-variable fields, enter the variable **name**, not its secret value.
LeanTrace provisions those variables on the server. Obtain an SFTP fingerprint
from the server owner through a trusted channel.
The HTTPS creation workflow does not accept redirects, embedded credentials,
Authorization headers or Cookie headers. Kafka creation uses JSON with records path `item`.

## Schedule collection and Silver processing

**Open:** Sources → Connections & schedules → select a configured source.

1. Enter **Extract every (minutes)** for collection and **Silver every (minutes)**
   for validation. A blank interval means that step is not scheduled.
2. Set **Active**, then select **Save schedule**.
3. Review **Scheduled runs** for the time, source, step, status and detail.

Collection and Silver have separate schedules. Schedule the stages according to
when fresh source data becomes available and when consumers need a publication.
A late scheduled step runs once; missed turns are not replayed as a backlog.
Scheduling depends on the hosted application being operational.

## Prepare formats and cleaning

**Open:** Silver → Formats & cleaning.

**Outcome:** explicit conversions before business validation, with Raw preserved.

1. Select the dataset and choose **Add column conversion**.
2. Select the Raw field, target Silver column and conversion settings shown by the editor.
3. Enter a representative record in **Sample JSON** and select **Preview conversions**.
4. Check the converted values and any failure reason.
5. Use **Apply this plan to subsequent Silver runs** as intended and select
   **Save and activate new version**.
6. Confirm the saved status. **Reload saved plan** retrieves the stored configuration.

The preview converts only the entered record. It does not publish data or apply
business rules. Conversion output must fit the source's configured Silver schema.
Conversion failures retain the original record and its reason in quarantine.
Existing runs retain the format-plan version they used.

## Define keys and relationships

**Open:** Silver → Keys & relationships.

1. Select the dataset.
2. Under **Primary key**, select the columns that identify a record. Column order
   determines a composite key.
3. Under **Foreign keys**, choose **Add relationship** and map columns to the
   complete primary key of the referenced dataset.
4. Publish the referenced dataset's Silver data before processing the dependent dataset.
5. Select **Save a new version** and confirm the saved configuration.

**Possible matches** suggests columns with matching names and types. Review their
business meaning; suggestions do not activate themselves.

Duplicate primary keys block publication. With an active business contract,
missing primary keys go to quarantine. Without one, missing primary keys require
an explicit retry choice. Unmatched foreign keys block the run rather than silently
removing records.

**Export as JSON** downloads saved key and relationship settings across datasets.
Save changes before exporting. Viewing a published key version does not restore it.

## Create and activate business rules

**Open:** Silver → Business rules.

**Outcome:** a versioned contract explaining which records may continue.

1. Select the dataset and a published **Silver run for preview**.
2. Enter a **Contract name** and select **Add rule**.
3. Choose the column and condition. Add further conditions as needed.
4. Select **Preview up to 50 Silver rows** and inspect the results.
5. Select **Save new draft version**.
6. In **Saved versions**, select **Activate for subsequent runs** on the intended version.
7. Confirm the displayed active contract before running Silver again.

| Condition | Meaning |
| --- | --- |
| Required | Rejects NULL; empty text can still pass |
| Nonempty text | Rejects NULL, empty text and whitespace-only text |
| Positive number | Requires a value greater than zero |
| Minimum / Maximum | Applies the inclusive boundary entered |
| Text pattern | Requires a full match against the configured pattern |
| Custom SQL / compare columns | Applies a SQL condition, including comparisons between columns |

Every condition must evaluate to true. False and NULL results send the row to
quarantine. Dataset-wide uniqueness and relationships belong in Keys & relationships.

**Example:** an order amount must be positive and its reference must contain text.
Use **Positive number** on the amount and **Nonempty text** on the reference.
This is an illustrative rule, not a preconfigured dataset.

Saving a draft does not activate it. Loading an older version copies its rules
into the editor; saving creates another version. Existing runs keep their original contract.

## Run Silver and review results

**Open:** Monitoring → Runs & notifications.

1. Under **Prepare Silver**, choose the source.
2. Where available, review and save extraction settings. Select **Extract to Raw**
   to collect a new snapshot. Extraction and validation are separate actions.
3. Select **Run Silver**.
4. Read the result: **Run identifier**, **Accepted rows** and **Preserved rejected rows**.
5. Inspect **Notifications** for rejection counts and messages.
6. Open Silver → Data, choose the **Source** and **Published run**, and inspect the accepted preview.

Silver Data previews at most 50 records. That is a preview limit, not the dataset's
row count. Select a different published run to inspect an earlier result.

When missing primary keys block a run without an active business contract, inspect
the error before accepting an explicit exclusion/retry. Excluded records are preserved.
Do not confuse this choice with duplicate or relationship failures, which remain blocking.

**Keep the evidence:** note the run identifier, accepted and rejected counts, and
configuration versions when investigating a result. Rejected rows remain separate
from accepted data and carry rejection reasons.

## Publish Gold

**Open:** Monitoring → Runs & notifications.

**Outcome:** a business dataset computed from completed Silver data.

### Publish manually

1. Ensure the required Silver run completed successfully.
2. Under **Publish Gold**, select a configured **Gold table**.
3. Check the displayed source, then select **Publish Gold**.
4. Read the publication result and refresh Gold to inspect the available table.

The selector lists configured Gold tables. If your desired table is absent, contact
LeanTrace to provision its definition; this selector does not create arbitrary tables.

### Schedule a publication

1. Under **Automatic Gold publication**, choose the Gold table.
2. Enter **Interval in minutes** and the **Gold SELECT over Silver**.
3. To inspect all columns during initial configuration, the editor supports:

   ```sql
   SELECT * FROM silver
   ```

4. Enable **Enable automatic publication** and choose **Save schedule**.
5. Review schedule status and execution events.

Each interval checks the latest completed Silver run for the configured source.
A new Gold version is published when the input run or SQL changes.
The publication SELECT transforms Silver. It is different from a consumer's
read-only query over already published Gold tables.

## Query Gold as a consumer

**Open:** Gold → Data & SQL. Consumers arrive in this workspace.

1. Select **Refresh Gold** to load the published catalog.
2. Read **Available tables** and use the exact table names shown there.
3. Enter a read-only SQL query and select **Execute query**.
4. Inspect **Query results**.
5. Select **Save draft** to keep the query for later use.

For example, if the catalog contains `noaa_alerts`, a small preview is:

```sql
SELECT * FROM noaa_alerts LIMIT 20;
```

Use your actual published table name; `noaa_alerts` is an example from the demonstrated workflow.
Saving a draft does not publish a table or execute a transformation. A saved custom
query is not automatically executed on reload; choose **Execute query** to run it.
An empty catalog means a Gold table must first be published by an administrator.

## Connect a destination and BI

**Open:** Administration → Destinations & BI.

**Outcome:** verified Gold available in the database read by your reporting tool.

1. Select **Storage type** and inspect the displayed connector.
2. For PostgreSQL, enter host, port, database, schema, publisher username and TLS settings.
   Enter the publisher password through the form.
3. For the Cloud/MotherDuck connector, enter the database, schema and the name of
   the server environment variable containing the token. LeanTrace provisions the variable.
4. Select the published **Gold tables to synchronize**. Unpublished tables cannot be selected.
5. Optionally enable **Synchronize selected tables after each successful Gold publication**.
6. Select **Save destination**, then **Test connection**.
7. Select **Synchronize Gold now** for an explicit transfer.
8. Review the table-level result and **Synchronization history**.

The destination database administrator prepares the schema and publisher write permissions.
Use separate read access for the BI tool. The connection details appear under
**Connect your BI tool** after saving. Choose the connector matching the database
in Tableau or Power BI, then configure live access or refresh in that product.

The PostgreSQL password stays in server memory and must be entered again after an
application restart. Contact LeanTrace when a server-side secret needs provisioning.

Gold publication, destination transfer and BI reading are separate steps. A destination
failure does not remove the published Gold snapshot. A successful connection test
checks the destination and schema permissions; review the transfer result separately.

### When destination history is enabled

History retains publication runs in addition to the current destination state.
Review the per-table history status: **Current Gold synchronized; history incomplete**
means the current table was transferred but history needs attention. Preserve the
reported error and run identifier when contacting LeanTrace. History selection is
part of saved configuration; the current editor preserves it rather than offering
a separate history setup control. Ask LeanTrace to configure or change that selection.

## Configure notifications and email

**Open:** Administration → Notifications & email.

1. Enter the sender address, **Administrator recipients** and **Consumer recipients**.
   Use one address per line, or separate addresses with commas or semicolons.
2. Select **Save configuration**.
3. Under **SMTP connection**, enter the provider's host, port, encryption, username
   and password/app password. The provider must authorize the sender address.
4. Select **Save SMTP connection**.
5. Inspect the email previews, then choose **Send test email**.
6. Check the recipient mailboxes and displayed channel status.

A test sends a separate message to each saved recipient. Admin notifications carry
operational diagnostics and quarantine details. Consumer notifications describe
impact on their data and publication completeness. Previews contain illustrative data.

The SMTP password remains in server memory and must be re-entered after an application
restart. SMTP acceptance is not confirmation that a message reached the inbox.
Application notifications remain available independently of email delivery.

In Monitoring → Runs & notifications, select **Refresh notifications** to inspect
recent events. Mark a notification as read using its displayed action after reviewing it.

## Manage accounts

**Open:** Administration → Accounts.

| Task | Steps | Result |
| --- | --- | --- |
| Invite someone | Enter work email, select Consumer or Administrator, then Send invitation | A single-use invitation valid for 72 hours |
| Unlock an account | Enter the person's email, then Unlock account | The administrator removes the account lock |
| Reset a lost or changed authenticator | Enter email, then Reset two-factor | Open sessions end and recovery codes stop working; the person enrolls again at next sign-in |
| Remove a departing person | Enter email, then Delete account | Account credentials and sessions are removed; past journal events remain |

You cannot unlock, reset two-factor access or delete your own account through these
controls. Another administrator handles those actions; contact LeanTrace if none is
available. Maintaining a second administrator enables your team to handle account
recovery without waiting for support.

Six wrong passwords lock an account. Three wrong authenticator codes also trigger
an account lock. The same email may be invited again after account deletion.
Company network allowlist changes are handled by LeanTrace.

## Follow a result back to its inputs

**Outcome:** investigate a published result using identifiable processing evidence.

1. Identify the Gold table and the result being investigated.
2. In Monitoring, identify the relevant publication and its run identifier.
3. Select the associated source and published Silver run in Silver → Data.
4. Check its accepted/rejected counts and notifications.
5. Compare the format plan, keys and active business-contract versions used by that run.
6. For source-file verification, use the retained Raw file and its recorded SHA-256
   fingerprint with LeanTrace's assistance when the evidence is outside the customer UI.
7. If the question concerns an external database, compare the destination's synchronization
   event and Gold run with the publication you intended to transfer.

A file fingerprint checks byte integrity. Business rules establish the acceptance
conditions you configured. Keep those two kinds of evidence distinct.
The access/security journal records sign-ins, lockouts, unlocks, address changes
and refusals; entries cannot be edited or deleted through the application.
This guide does not imply a customer-facing journal browser or Raw download button.

## Resolve common situations

| What you see | What to do |
| --- | --- |
| Access denied before sign-in | Check that you are on the authorized company network; ask LeanTrace to review the allowlist |
| Invitation invalid or expired | Ask an administrator for a new invitation and use the newest email |
| Incorrect authenticator code | Check the current code and the phone's time; use a saved recovery code if needed |
| Account locked | Ask another administrator to unlock it |
| Session expired | Sign in again; verify saved settings before repeating an action |
| No sources in a selector | Create a source or ask an administrator to configure it |
| Format preview succeeds but Silver fails | Inspect the complete run error, schema requirements, keys and business rules; a one-record preview does not validate the whole dataset |
| Duplicate keys or unmatched relationship | Inspect the relevant key configuration and source records; publish referenced Silver first |
| Rule saved but not applied | Check that the intended contract version was explicitly activated, then process a subsequent run |
| Only 50 Silver records visible | This is the preview limit; inspect the run counts for total accepted/rejected rows |
| No Gold tables available | Publish a configured Gold table, then Refresh Gold |
| Publication result could not be confirmed | Refresh Gold and check status before retrying |
| Destination test/sync unavailable | Save changes, confirm published-table selection and supply the required credentials |
| Current Gold synchronized; history incomplete | Preserve the history error and run identifier; ask LeanTrace to inspect history separately |
| Email missing after a test | Check saved recipients, sender authorization, channel status and the destination mailbox |
| Settings changed in another session | Reload saved settings and review them before saving again |

For support, send the workspace, source/table name, run identifier, event time and
exact displayed error. Do not send passwords, tokens, private keys or recovery codes.

## Daily operating checklist

**Administrator**

- Review source schedule events and recent runs.
- Inspect accepted and quarantined counts and read notification reasons.
- Confirm the intended contract versions before the next processing cycle.
- Check Gold publication status and selected destination synchronization results.
- Confirm email delivery through channel status and mailbox checks when relevant.
- Save edits before signing out and keep a second administrator available for recovery.

**Consumer**

- Refresh the Gold catalog, select the relevant published dataset and execute the query.
- Save useful SQL drafts.
- For an unexpected result, provide the table, query and observation time to an administrator.

## Explore the platform

- [Watch the real workspace](https://leantrace.org/demo.html)
- [Review the qualification report](https://leantrace.org/engineering.html#pipeline-trial)
- [Compare hosted plans](hosted-plans.md)
- [Contact LeanTrace](mailto:contact@leantrace.org)
