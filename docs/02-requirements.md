# Requirements

The report supports 2 main decisions: which brands, models and part types drive revenue and profit, and consumer trends in the last 30 days. Revenue, profit and brand performance are must-haves. The backlog requirements of support and inventory are nice-to-haves, currently blocked by missing source data and upstream fixes.

## Functional requirements


| ID    | Requirement                                                                                                                                                  | Acceptance                                                                                                                                                   |
| ----- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| FR-01 | The report shows key KPIs: Total Orders, Total Sales, and Total Profit.                                                                                      | All measures are defined at order grain; the cards and brand chart show the intended metrics; Gross Profit is before the fee and Total Profit after it.      |
| FR-02 | The report has a monthly dashboard that compares the last 30 days with the 30 days before, anchored to the newest order date.                                | Both windows end on the newest order date and do not overlap; orders, gross revenue and customers show current, previous and change values.                  |
| FR-03 | The report shows performance by brand, model and part type, with filtering.                                                                                  | The Brands and Types page renders, responds to the date filter and shows brand, model and part-type comparisons without broken visuals.                      |
| FR-04 | The model distinguishes orders, kits and parts at their defined grains; volume measures use the correct grain. Parts multiply per-kit quantity by kit count. | Orders, kits and parts use separate measures at their defined grains; the parts measure applies the kit multiplier; the definitions and report should match. |
| FR-05 | The model distinguishes full refunds from matched refunds, discloses refunds without a matching order and defines Refund Rate on matched refunds.            | Full, matched and unmatched refunds are reported separately; Refund Rate uses matched full refunds; the refund card and definitions agree.                   |

## Nice-to-have (Backlog)


| ID    | Requirement                                                                                                                    | Acceptance                                                                                       |
| ----- | ------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------ |
| FR-06 | The report shows current inventory by product and type, including low-stock products. Inventory is not filtered by order date. | The Inventory page shows current stock by product and type; low-stock products are identifiable. |
| FR-07 | The report shows the support backlog by status and over time, including the `New` backlog.                                     | The support page shows the `New` backlog, tag split, backlog by year and monthly volume.         |


## Non-functional requirements


| ID     | Requirement                                                                                                                                | Acceptance                                                                                         |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------- |
| NFR-01 | NDA: No personal data appears in the model or any published artifact. The published report runs on synthetic data with the same structure. | No buyer name, email, address, phone, GST ID, ticket body or customer name; exclusions documented. |
| NFR-02 | Validation results, metric definitions and known limitations are documented with the report.                                               | Definitions, validation and limitations exist and are consistent.                                  |


## Out of scope

Cross-marketplace comparison, inventory optimisation, real-time refresh, forecasting and source-system changes, etc..

## User stories

Stories are written from the two decision roles, the business owner and the head engineer.

## US-01 — Revenue and profit overview

As the business owner, I want total sales and total profit with gross revenue and gross profit defined, so that I can judge the month without rebuilding the calculation.

- Total Sales and Total Profit are on the sales page.
- Gross Revenue appears in the brand chart; Gross Profit is defined in the reference documentation.
- Gross Profit and Total Profit are distinguished as before and after the processing fee.

## US-02 — Direction over the last 30 days

As the business owner, I want the last 30 days compared with the 30 before, so that I can see whether the business is improving.

- Orders, gross revenue and customers show current, previous and change.

## US-03 — Brand, model and type performance

As the business owner, I want to compare brands, models and part types, so that I can decide what to stock and promote.

- The Brands and Types page renders and filters by date.
- The brand-model bridge and product types stay consistent with the catalogue.

## US-04 — Orders, kits and parts

As the business owner, I want order volume, kit count and parts separated, so that I do not read parts as orders.

- Orders, kits and parts use their own grain.
- Parts multiply per-kit quantity by kit count.

## US-05 — Refunds and unmatched refunds

As the business owner, I want track refund statuses to orders, so that I can see refund exposure without overstating the match.

- Full refunds and matched refunds are separate values.
- Refunds without an order are disclosed.
- Refund Rate uses matched refunds.

## US-06 — Current inventory

As the business owner, I want current stock by product and type, so that I can see what is available and what is low.

- The inventory total is visible.
- The page is not filtered by order date.
- Low-stock products are identifiable.

## US-07 — Support backlog

As the business owner, I want the support backlog by status and time, so that I can see where service is accumulating.

- The `New` backlog is visible, with tag mix, backlog by year and monthly volume.
- The full status-by-year mix is not built; accepted as a limitation.
- The source priority field is not used because it is effectively constant.

## US-08 — Numeric accuracy

As the head engineer, I want definitions, validation results and limitations beside the report, so that I know which upstream fixes matter.

- Metric definitions and the processing-fee and kit assumptions are written.
- Validation covers technical model checks and limitations.
- No personal data appears in the synthetic published model.

## Requirement traceability matrix

This matrix links every requirement in this document to its user story and UAT case. Status follows `05-uat.md`; exact synthetic values are not acceptance evidence.


| Requirement | Priority     | Story | UAT            | Status  | Evidence                                                                  |
| ----------- | ------------ | ----- | -------------- | ------- | ------------------------------------------------------------------------- |
| FR-01       | Must         | US-01 | UAT-01, UAT-02 | Pass    | Money measures reconcile; Gross and Total Profit are distinguished        |
| FR-02       | Must         | US-02 | UAT-03         | Pass    | Last and previous 30-day windows are contiguous                           |
| FR-03       | Must         | US-03 | UAT-04         | Pass    | Brands and Types renders and filters                                      |
| FR-04       | Must         | US-04 | UAT-05         | Pass    | Orders, kits and parts use their defined grains                           |
| FR-05       | Must         | US-05 | UAT-06         | Pass    | Full, matched and unmatched refunds are separate                          |
| FR-06       | Nice-to-have | US-06 | UAT-07         | Partial | Inventory total is visible; numbers not accurate due to static data       |
| FR-07       | Nice-to-have | US-07 | UAT-09         | Partial | Support page exists; tickets not traced to orders yet due to missing data |
| NFR-01      | Must         | US-08 | UAT-10         | Pass    | No personal fields in the published model                                 |
| NFR-02      | Must         | US-08 | UAT-08         | Pass    | Definitions, validation and limitations exist                             |


UAT-11 and UAT-12 are general freshness and usability checks, not requirement-traceable cases.

Coverage: all nine requirement IDs have a story and at least one UAT case.