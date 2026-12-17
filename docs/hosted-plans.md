# LeanTrace hosted plans

Monthly subscriptions in USD, excluding taxes.

LeanTrace serves organizations of any size, including large enterprises. Each deployment is defined by its sources, processing capacity, access requirements and contractual service commitments.
LeanTrace delivers the agreed processing and operating service. Customers define
their source access, business rules and expected outputs.
[Service scope and responsibilities](https://leantrace.org/policies.html#service-scope).

| Plan | Administrators | Consumers | Monthly price |
| --- | ---: | ---: | ---: |
| Starter | 2 | 10 | $2,000 |
| Team | 3 | 20 | $4,500 |
| Growth | 5 | 50 | $7,000 |
| Enterprise | Custom | Custom | From $30,000 |

LeanTrace hosts and operates the platform. Customers connect supported sources,
configure business rules and use published datasets. The framework source code
is private. This repository remains a free, standalone local exercise.


All plans include platform hosting and operation, maintenance and updates,
Raw preservation with SHA-256 fingerprints, configured Silver checks, rejection
quarantine with reasons, scheduled Gold publication, facts and dimensions, and
source-to-output traceability with publication fingerprints.
An access and security journal records who did what and when; entries cannot be
edited or deleted through the application.
Consumer accounts access the Gold SQL workspace.

## Technical allowances

| Plan | Connected sources | Published Gold tables | Incoming data/month |
| --- | ---: | ---: | ---: |
| Starter | 5 | 10 | 100 GB |
| Team | 10 | 20 | 250 GB |
| Growth | 15 | 30 | 500 GB |
| Enterprise | Contractual | Contractual | Contractual |

There is no per-source charge or automatic usage overage. Extensions require agreement before a plan change.
The service agreement confirms processing frequency, concurrency and retention,
and the processing and storage envelope before activation.

## Onboarding and support

| Plan | Initial onboarding — once at setup | Monthly operations accompaniment | Support — first human response time |
| --- | --- | --- | --- |
| Starter | Documentation and 30 minutes of guided setup | Operational support | Within 8 business hours |
| Team | Documentation and 1 hour of guided setup | 1 hour per month | Within 8 business hours |
| Growth | Documentation and 2 hours of guided setup | 2 hours per month | Within 4 business hours |
| Enterprise | Technical scoping and a tailored deployment plan | Named contact and monthly operations review | Response time specified in the contract |

Business hours: Monday–Friday, 09:00–18:00 in the contractual time zone, excluding
agreed public holidays. Response targets concern the first human response, not
guaranteed resolution. Onboarding covers workspace access, supported-source
connection procedures, rule configuration and the first publication workflow.
Initial onboarding takes place once at setup and is separate from monthly
operations sessions. Operations sessions review execution
results, configuration and operational questions. Customers manage source access,
business rules and downstream BI tools.

## Enterprise deployment

Enterprise includes reserved processing capacity, a tailored deployment plan,
a named contact and a monthly operations review. The agreement specifies accounts,
source and table allowances, processing frequency and concurrency, retention,
backups, restoration, support coverage, availability and recovery commitments.

[View plans on the website](https://leantrace.org/pricing.html) or
[contact LeanTrace](mailto:contact@leantrace.org) to scope a deployment.

## Commercial questions

### Which plan should we choose?

Choose the plan whose account allowances, connected sources, Gold tables, monthly data allowance and service commitments match your deployment. Starter includes 2 administrators and 10 consumers; Team 3 and 20; Growth 5 and 50. Enterprise provides tailored capacity and contractual commitments. Plan selection follows the agreed service scope.

### What are the subscription prices?

Starter is $2,000/month, Team $4,500/month and Growth $7,000/month. Enterprise starts at $30,000/month with a tailored quote. Prices are in USD excluding taxes. [Compare all plans and included services](https://leantrace.org/pricing.html).

### What is included in the subscription?

LeanTrace hosts and operates the platform. Every plan includes platform maintenance and updates, Raw preservation with SHA-256 fingerprints, configured Silver quality checks, rejected records retained with reasons, Gold publication and source-to-output traceability. Onboarding, accounts and support are included according to your plan.

### Do we have to host LeanTrace or obtain its source code?

No. LeanTrace hosts and operates the processing platform and its resources. Your team connects supported sources and configures its workflows. The framework source code remains private. The free GitHub sandbox is a separate local example.

### What is the difference between an administrator and a consumer?

Administrators configure sources, rules, publication queries and schedules, and manage workspace accounts within their permissions. Consumers use the Gold SQL workspace and the datasets they are authorized to access.

### Are traceability and quality checks reserved for Enterprise?

No. Raw integrity fingerprints, configured Silver checks, rejection quarantine and Gold publication are part of every plan. Plans differ in included accounts, technical allowances, accompaniment and support.

### What are the technical limits?

Starter includes up to 5 connected sources, 10 published Gold tables and 100 GB of incoming data per month. Team includes 10 sources, 20 Gold tables and 250 GB/month. Growth includes 15 sources, 30 Gold tables and 500 GB/month. Enterprise allowances are specified in the agreement.

### Are we charged for each source or each additional gigabyte?

The subscription is a fixed plan with included technical allowances. There is no separate per-source charge or automatic usage overage bill. An extension or plan change is agreed before it is applied.

### What happens if our needs exceed the plan?

Contact LeanTrace to agree an appropriate capacity extension or plan change. The service agreement records the applicable limits and how reaching them is handled. There is no automatic overage charge; an allowance is not an unlimited processing commitment.

### Can we add accounts or change plans?

Yes. Discuss the additional administrator or consumer accounts, source connections or processing capacity you need with LeanTrace. The price and effective date of the revised scope are agreed before the change.

### Does incoming volume alone determine performance?

No. Processing frequency, concurrent workflows, data formats and transformation queries also affect the required resources. LeanTrace scopes the processing and storage envelope with you before activation, including retention needs.

### What does onboarding include?

Documentation and guided configuration of workspace access, supported-source connections, business rules and the first publication workflow. Starter includes 30 minutes of guided setup; Team 1 hour; Growth 2 hours. These are initial sessions, once at setup. Enterprise includes technical scoping and a tailored deployment plan.

### How many operations sessions are included each month?

Starter includes operational support with no scheduled monthly session. Team includes 1 hour per month. Growth includes 2 hours per month. Enterprise includes a named contact and a monthly operations review. These sessions are separate from initial onboarding.

### How quickly will a human answer a support request?

Starter and Team have a first-response target of 8 business hours; Growth 4 business hours. Enterprise response times and coverage are specified in the contract. Business hours are Monday–Friday, 09:00–18:00 in the contractual time zone, excluding agreed public holidays. These are first human response targets, not guaranteed resolution times.

### What changes with Enterprise?

Enterprise includes technical scoping, a tailored deployment plan, reserved processing capacity, a named contact and a monthly operations review. The agreement specifies account and data allowances, processing frequency and concurrency, retention, backups, restoration, support coverage and availability and recovery commitments.

### Are BI subscriptions and destination database costs included?

The listed subscriptions cover the LeanTrace service. Your BI tools and external destination databases are separate services. The proposal identifies the hosting and destination arrangements and any costs outside the LeanTrace subscription.

### Which sources and destinations can we connect?

LeanTrace connects CRM APIs, files, feeds, databases, object storage and message streams. CRM records use bearer-token or OAuth authentication and configured pagination; follow the [CRM connection guide](https://leantrace.org/user-guide.html#connect-a-crm). Published Gold datasets can be synchronized to a configured destination. We confirm the connector, authentication and data format for your source during scoping. See the [solution overview](https://leantrace.org/solution.html) and [workflow demonstration](https://leantrace.org/demo.html).

### Does our BI tool control whether processing completes?

No. Gold publication and destination transfer are separate from BI access. Your BI tool reads the published destination independently; a user does not need to open a dashboard for the internal workflow to run.

### What does the audit trail record?

The access and security journal records sign-ins, lockouts, unlocks, address changes and refused addresses, with who, what and when. Entries cannot be edited or deleted through the application. Data integrity fingerprints and workflow provenance provide separate evidence about received files and published results.

### Where are hosting, retention and backup arrangements described?

The customer service agreement records hosting location, access permissions, retention periods, backup arrangements, restoration and deletion procedures before activation. The published pricing table does not promise unlimited historical storage. See [data handling](https://leantrace.org/policies.html#data).

### What remains our responsibility?

Your organization manages access to its source systems, defines its business validation rules and the datasets it wants to publish, and manages downstream BI tools. LeanTrace operates and maintains the hosted processing platform. The service agreement records the responsibilities for the deployment.

### Can we evaluate LeanTrace before subscribing?

You can watch the [product demonstrations](https://leantrace.org/demo.html), inspect the [engineering reports](https://leantrace.org/engineering.html), and run the free [standalone GitHub sandbox](https://github.com/chouaibmouidis-py/leantrace-sandbox). Contact LeanTrace to discuss an evaluation using a defined workflow; its scope and commercial terms are agreed separately.

### How do we subscribe and how is billing arranged?

Contact LeanTrace with your sources, intended workflows, account needs and publication schedule. The proposal states the selected plan, service scope, applicable taxes, payment schedule, activation and any separately scoped work. Subscription duration, renewal and cancellation terms are specified in the agreement.

### How are data return and deletion handled when the service ends?

The service agreement specifies data return, the export scope and format, the retrieval period and the deletion procedure, including the treatment of backups. These arrangements are agreed before activation.

### What evidence can our technical team review?

The engineering paper documents the 66-hour ingestion trial and the separate approximately 36-hour workflow qualification across 15 configured sources and 22 Gold tables. The latter verified 41,533 files with zero integrity errors and records recovery after both memory stops. Read the [qualification scope and results](https://leantrace.org/engineering.html#pipeline-trial).
