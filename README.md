# Ecommerce Analytics

A portfolio case study for an order-to-support business, based on real stakeholder discovery. Organization details are redacted under NDA; the published dataset, report and screenshots are synthetic. It covers revenue and profit, brand and product performance, inventory visibility, support backlog and the data gaps that limit those answers.

The dataset is generated. The report, measures and validation show the method, not a real company’s results. No real customer or business rows are published.

## Report pages


| Page               | Purpose                                            |
| ------------------ | -------------------------------------------------- |
| Monthly Dashboard  | Rolling 30-day cards and monthly direction         |
| Sales Overview     | Money trends over time, brand mix and order volume |
| Brands and Types   | Brand, model and product-type comparison           |
| Inventory          | Current stock by product and type                  |
| Support Operations | Backlog, status, tag mix and resolution time       |


## Screenshots

### Monthly Dashboard

![Monthly Dashboard](screenshots/Monthly%20Dashboard.png)

### Sales Overview

![Sales Overview](screenshots/Sales%20Overview.png)

### Brands and Types

![Brands and Types](screenshots/Brands%20and%20Types.png)

### Inventory

![Inventory](screenshots/Inventory.png)

### Support Operations

![Support Operations](screenshots/Support%20Operations.png)

## Technical Documentation:

he numbered documents show the analysis and delivery work behind the report: discovery, requirements, metric definitions, model design, validation, user stories, UAT, decisions and limitations.


| Document                                                 | What it captures                                                                |
| -------------------------------------------------------- | ------------------------------------------------------------------------------- |
| [01 — Discovery](docs/01-discovery.md)                   | Stakeholder roles, decision context, real interviews and the redaction boundary |
| [02 — Requirements](docs/02-requirements.md)             | Functional and non-functional requirements                                      |
| [03 — Metric definitions](docs/03-metric-definitions.md) | KPI formulas, grains and assumptions                                            |
| [04 — Data model](docs/04-data-model.md)                 | Table grains, keys, relationships and modeling constraints                      |
| [05 — Validation](docs/05-validation.md)                 | Technical checks, evidence and status                                           |
| [06 — User stories](docs/06-user-stories.md)             | Role-based stories and requirement traceability                                 |
| [07 — UAT](docs/07-uat.md)                               | Acceptance tests and sign-off                                                   |
| [08 — Decisions](docs/08-decisions.md)                   | Architecture decision records                                                   |
| [09 — Limits](docs/09-limits.md)                         | Limitations, actions and BPMN steps                                             |


## Data model

![Data model](screenshots/Data%20Model.png)

The model uses Order and OrderLine facts, product, customer and date dimensions, a one-to-one refund fact, and a separate support star. It reconciles to the synthetic generator. For table grains, keys and caveats, see [04-data-model.md](docs/04-data-model.md).

## Process model(BPMN)

![Illustrative order and support process](docs/bpmn/bpmn-as-is.svg)

## Validation

Technical validation covers keys, relationships, date filtering, measure grains and formulas; UAT separately covers requirement acceptance. Exact synthetic values are fixtures, not business results. For checks and statuses, see [05-validation.md](docs/05-validation.md); for acceptance, see [07-uat.md](docs/07-uat.md).

## Repository map

```text
.
├── .gitignore
├── README.md
├── data/
│   ├── scripts/
│   │   └── generate_synthetic.py
│   └── synthetic/
├── docs/
│   ├── 01-discovery.md
│   ├── 02-requirements.md
│   ├── 03-metric-definitions.md
│   ├── 04-data-model.md
│   ├── 05-validation.md
│   ├── 06-user-stories.md
│   ├── 07-uat.md
│   ├── 08-decisions.md
│   ├── 09-limits.md
│   └── bpmn/
│       ├── bpmn-as-is.bpmn
│       └── bpmn-as-is.svg
├── pbix/
│   └── Ecommerce-Analytics.pbix
└── screenshots/
```

## Reproduce

```bash
python3 data/scripts/generate_synthetic.py
```

The generator uses a fixed seed and writes `data/synthetic/`. It does not read real business data. Open the published report from `pbix/Ecommerce-Analytics.pbix`.

## Limitations

The current data export cannot attribute tickets to orders, has no order-status or delivery event history, and treats inventory as a snapshot. For the full limitation and recommendation table, see [09-limits.md](docs/09-limits.md).