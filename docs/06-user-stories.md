# User stories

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

As the business owner, I want refunds tied to orders, so that I can see refund exposure without overstating the match.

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

## Traceability


| Story | Requirement   |
| ----- | ------------- |
| US-01 | FR-01         |
| US-02 | FR-02         |
| US-03 | FR-03         |
| US-04 | FR-04         |
| US-05 | FR-05         |
| US-06 | FR-06         |
| US-07 | FR-07         |
| US-08 | NFR-01, NFR-02 |
