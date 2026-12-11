# UAT

Expected results describe observable behaviour, not seed-specific synthetic values.

Requirement-to-story-to-test traceability is in [`02-requirements.md`](02-requirements.md#requirement-traceability).

## Cases


| ID     | Req    | Test                                                                            | Expected                                                                                                 | Actual                                                                | Status  |
| ------ | ------ | ------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------- | ------- |
| UAT-01 | FR-01  | Check the four money measures against the definitions.                          | All four measures reconcile to their definitions; cards and brand chart show the intended metrics.       | Values reconcile; cards and chart are populated.                      | Pass    |
| UAT-02 | FR-01  | Confirm Gross Profit is before the processing fee and Total Profit is after it. | Definitions distinguish the two; the report shows Total Profit and the brand chart shows Gross Revenue.  | `03` defines both; report shows Total Profit and brand Gross Revenue. | Pass    |
| UAT-03 | FR-02  | Compare the last 30 days with the previous 30.                                  | Both windows end on the newest order date, are contiguous, and show current, previous and change values. | Windows are contiguous and populated.                                 | Pass    |
| UAT-04 | FR-03  | Open Brands and Types, change the date filter, and inspect the charts.          | Page renders; filter applies; charts remain readable.                                                    | Page renders and filters.                                             | Pass    |
| UAT-05 | FR-04  | Check orders, kits and parts in the measures and definitions.                   | Orders, kits and parts use separate grains; the parts measure applies the kit multiplier.                | Model measures and definitions agree.                                 | Pass    |
| UAT-06 | FR-05  | Check refunds, matched refunds and Refund Rate.                                 | Full, matched and unmatched refunds are separate; Refund Rate uses matched full refunds.                 | Logic matches; unmatched refunds are disclosed.                       | Pass    |
| UAT-07 | FR-06  | Open Inventory and check the stock total.                                       | The inventory total is visible; no order-date slicer.                                                    | Total is visible; no date slicer.                                     | Partial |
| UAT-08 | NFR-02 | Check definitions, validation and visual references.                            | Definitions and validation exist; visual references resolve; no PII.                                     | Documents exist; references resolve; no PII.                          | Pass    |
| UAT-09 | FR-07  | Open Support Operations and check the backlog and tag split.                    | The `New` backlog, monthly volume and tag mix are visible.                                               | Cards and tag chart match.                                             | Partial |
| UAT-10 | NFR-01 | Inspect the model for personal fields.                                          | No name, email, address, phone, GST ID or ticket body.                                                   | No personal fields; customer key only.                                | Pass    |
| UAT-11 | —      | Confirm freshness behaviour.                                                    | Fixed synthetic extract; date range documented; manual refresh.                                          | Documented; refresh manual.                                           | Pass    |
| UAT-12 | —      | Navigate every page at 1280 × 720.                                              | All pages render; navigation works; no broken visuals.                                                   | All pages render and navigate.                                        | Pass    |

## Sign-off


| Role           | Decision                    | Date      |
| -------------- | --------------------------- | --------- |
| Business owner | Accepted                    | 2026-09-10 |
| Analyst        | Tests executed and recorded | 2026-09-01 |
