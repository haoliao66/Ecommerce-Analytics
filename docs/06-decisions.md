# Decision log

## ADR-001 — Publish synthetic data only

**Context.** The portfolio needs a reproducible, inspectable model without real rows or identifiers. The synthetic generator already preserves the schema, row counts and documented distributions.

**Decision.** Publish the synthetic data, model and report. Keep the real-data working model out of the public repository. The synthetic generator is seeded and asserts its counts and relationships before writing the files.

**Consequences.** Reviewers can rerun the generator and inspect the data. The synthetic figures are not real results and must not be presented as such. The model structure and method remain comparable.

## ADR-002 — Rolling windows anchor to the last order date

**Context.** The extract is fixed. A `TODAY()`-based window empties as the data ages; a hard-coded date drifts; a date slicer filters the view without defining the window.

**Decision.** All rolling 30-day measures use the newest order:

```dax
Last Data Date = MAX ( 'Order'[CreatedAt] )
```

The previous window is `[Last Data Date] - 30`. Both use `DATESINPERIOD` over `DateTable`, so they are contiguous and cover 60 days.

**Consequences.** The dashboard stays populated after the extract stops; the last window ends on the newest order; a refresh or regenerated model moves the anchor automatically.

## ADR-003 — Profit is reported both gross and after the processing fee

**Context.** The processing fee is a real cost, but applying it silently makes the profit definition unauditable.

**Decision.** Report Gross Profit before the fee and Total Profit after it. Total Profit applies the documented assumption: Gross Profit × 0.968 − $0.50 per order.

**Consequences.** Both figures are auditable; the fee assumption is explicit and can be revised if the fee changes. Gross Profit is 227,961.57 and Total Profit is 218,934.80 in the synthetic model.

## ADR-004 — Line quantities are per kit

**Context.** `OrderQuantity` is the number of kits purchased, and each `ProductsSold` value is the number of that part per kit.

**Decision.** The line fact stores per-kit quantity. Parts sold and manufacturing cost multiply by `OrderQuantity`.

**Consequences.** Units Sold is 12,619 parts and kit-adjusted manufacturing cost is 67,866.52. Summing line quantities without the multiplier would understate both.

## ADR-005 — Support tickets stay outside the sales calendar

**Context.** Tickets cover 2016-2026, while orders start in December 2020. The `DateTable` spans 2016-2026 but is a sales calendar. Ticket records include customer names, message bodies, order history and assignee fields, and tickets have no reliable order key. A shared calendar would imply a sales-date relationship the ticket process does not have.

**Decision.** Keep `Ticket` and `TicketTag` as a separate operational star. `Ticket` is the fact, `TicketTag` is a many-to-many bridge, and the only relationship is `Ticket[ID]` to `TicketTag[ID]`. Do not relate tickets to `DateTable`; the support page uses `ConversationStartDate` and `Start Month`. Exclude customer name, messages, order history, assignee and related listing.

**Consequences.** Support history remains independent of the sales calendar. The report cannot attribute tickets to orders, products or staff, so it answers backlog, tag and status questions only.