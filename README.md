# Ecommerce Analytics

A portfolio case study for order-to-support analytics, based on a real ecommerce business. Organization details are redacted under NDA; the published dataset and report use synthetic data with the same structure as the real data, and the screenshots show that synthetic report. It covers revenue and profit, brand and product performance, inventory visibility, support backlog and the data gaps that limit those answers. No real customer or business rows are published.

## Report pages


| Page               | Purpose                                             |
| ------------------ | --------------------------------------------------- |
| Monthly Dashboard  | Rolling 30-day cards and monthly direction          |
| Sales Overview     | Revenue trends over time, brand mix and order volume |
| Brands and Types   | Brand, model and product-type comparison            |
| Inventory          | Current stock by product and type                   |
| Support Operations | Backlog, status, tag mix and resolution time        |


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

## Technical documentation

The numbered documents show the analysis and delivery work behind the report: discovery, requirements, metric definitions, model design, validation, user stories, UAT, decisions and limitations.


| Document                                                 | What it captures                                                              |
| -------------------------------------------------------- | ----------------------------------------------------------------------------- |
| [01 — Discovery](docs/01-discovery.md) | Stakeholder roles, decision context, real interviews and redaction boundaries |
| [02 — Requirements and stories](docs/02-requirements.md) | Functional and non-functional requirements, user stories and RTM |
| [03 — Model and metrics](docs/03-model-and-metrics.md) | Table grains, relationships, model constraints and KPI formulas |
| [04 — Validation](docs/04-validation.md) | Technical checks, evidence and status |
| [05 — UAT](docs/05-uat.md) | Acceptance tests and sign-off |
| [06 — Decisions](docs/06-decisions.md) | Architecture decision records |
| [07 — Limits](docs/07-limits.md) | Limitations, actions and BPMN steps |

## Data model

![Data model](screenshots/Data%20Model.png)

The model uses Order and OrderLine facts, product, customer and date dimensions, a one-to-one refund fact, and a separate support star. It reconciles to the synthetic generator. For table grains, keys and other details, see [03-model-and-metrics.md](docs/03-model-and-metrics.md).

## Process model (BPMN)

![Illustrative order and support process](docs/bpmn/bpmn-as-is.svg)

## Validation

Technical validation covers keys, relationships, date filtering, measure grains and formulas. UAT covers requirement acceptance. Exact synthetic values are not business results. For checks and statuses, see [04-validation.md](docs/04-validation.md); for acceptance, see [05-uat.md](docs/05-uat.md).

## Reproduce

```bash
python3 data/scripts/generate_synthetic.py
```

The generator uses a fixed seed and writes `data/synthetic/`. It does not read real business data. Open the published report from `pbix/Ecommerce-Analytics.pbix`.

## Limitations

- Upstream data quality: The current data export cannot attribute tickets to orders, has no order-status or delivery event history, and treats inventory as a snapshot. For the full limitation and recommendation table, see [07-limits.md](docs/07-limits.md).

## How this was built

Following IIBA’s recommendations ([Enrich Business Analysis Experience for Your Stakeholders Using AI Tools](https://www.iiba.org/business-analysis-blogs/enrich-business-analysis-experience-for-your-stakeholders-using-ai-tools/), IIBA Analyst Catalyst Blog), I used AI to produce a strong first draft from my own session notes, then manually reviewed, corrected and validated it against the model. The documentation was reconstructed after the working model was delivered.