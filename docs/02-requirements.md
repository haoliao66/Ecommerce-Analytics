# Requirements

The report supports 3 main decisions: which brands, models and part types drive revenue and profit; whether the last 30 days are improving; and how large the support backlog is. Revenue, profit and brand performance are must-haves. The support backlog is a should-have.

## Functional requirements


| ID    | Requirement                                                                                                                                                                                           | Acceptance                                                                                                                                              |
| ----- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------- |
| FR-01 | The report shows key KPIs: Total Orders, Total Sales, and Total Profit.                                                                                                                               | All measures are defined at order grain; the cards and brand chart show the intended metrics; Gross Profit is before the fee and Total Profit after it. |
| FR-02 | The report has a monthly dashboard that compares the last 30 days with the 30 days before, anchored to the newest order date.                                                                         | Both windows end on the newest order date and do not overlap; orders, gross revenue and customers show current, previous and change values.             |
| FR-03 | The report shows performance by brand, model and part type, with filtering.                                                                                                                           | The Brands and Types page renders, responds to the date filter and shows brand, model and part-type comparisons without broken visuals.                 |
| FR-04 | The model distinguishes orders, kits and parts at their defined grains; volume measures use the correct grain. Parts multiply per-kit quantity by kit count.                                          | Orders, kits and parts use separate measures at their defined grains; the parts measure applies the kit multiplier; the definitions and report agree.   |
| FR-05 | The model distinguishes full refunds from matched refunds, discloses refunds without a matching order and defines Refund Rate on matched refunds. The report's refund card uses the same definitions. | Full, matched and unmatched refunds are reported separately; Refund Rate uses matched full refunds; the refund card and definitions agree.              |


## Nice-to-have (Backlog)


| ID    | Requirement                                                                                                                    | Acceptance                                                                                                                                       |
| ----- | ------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| FR-06 | The report shows current inventory by product and type, including low-stock products. Inventory is not filtered by order date. | The Inventory page shows current stock by product and type; low-stock products are identifiable; the page has no order-date filter.              |
| FR-07 | The report shows the support backlog by status and over time, including the `New` backlog.                                     | The support page shows the `New` backlog, tag split, backlog by year and monthly volume; the full status-by-year chart is accepted as not built. |


## Non-functional requirements


| ID     | Requirement                                                                                                                                | Acceptance                                                                                                                 |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------- |
| NFR-01 | NDA: No personal data appears in the model or any published artifact. The published report runs on synthetic data with the same structure. | No buyer name, email, address, phone, GST ID, ticket body or customer name; exclusions documented.                         |
| NFR-02 | Validation results, metric definitions and known limitations are documented with the report.                                               | Definitions, validation and limitations exist; visual references resolve; no personal data appears in the published model. |


## Out of scope

Cross-marketplace comparison, inventory optimisation, listing-level analysis, real-time refresh, forecasting and source-system changes.