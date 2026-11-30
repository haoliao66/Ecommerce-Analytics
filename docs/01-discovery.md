# Discovery

The discovery work was conducted with real stakeholders during client analytics engagements. The engagement ran in weekly working sessions where analyst shows current state of report and receives feedback from stakeholders. Decisions that change the model or a metric are recorded in `08-decisions.md`.

 Note: under the signed NDA, the public artifacts show the method without disclosing client-identifying information, and the real-data working model remains private. The published model, screenshots and examples use generated rows with the same schema and process shape. The interviews were real; the published rows are generated and identifying details are redacted.

## Stakeholders

| Role           | Interest                                                         | Decision rights                                       |
| -------------- | ---------------------------------------------------------------- | ----------------------------------------------------- |
| Business owner | Revenue and profit, brand and model performance, support backlog | Scope, priorities and final sign-off                  |
| Head engineer  | Data access, definitions and feasibility                         | Data-source changes; can veto infeasible requirements |
| Analyst        | Build and validate report                                        | Technical design; no business sign-off                |

## Discovery questions

These were the working questions for the interviews; the answers are summarized and redacted.

| Question                                 | Answer                                                                                                                                                   |
| ---------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Which decisions must the report support? | Brand, model and part-type performance; revenue and profit; a monthly summary was later added for direction.                                                   |
| Which metrics?                           | Total Sales, Gross Revenue, Gross Profit, Total Profit, Total Orders, Kits Sold, Units Sold, Avg Shipping Cost, Customers, Full Refunds and Refund Rate. |
| Which data?                              | Orders, Products, BrandModels, ProductBrandModelRelation, refunds and support tickets from an online marketplace data export.                               |
| What is out of scope?                    | Multi-marketplace comparison, inventory optimisation, listing-level analysis and real-time refresh.                                                      |
| How fresh must it be?                    | A fixed extract, refreshed manually; the date range is documented.                                                                                       |
| Who signs off?                           | The business owner                                                                                                                                      |
| What does done mean?                     | Every must-have requirement passes UAT; should-haves may be partial with sign-off; limitations are documented.                                           |
