# Discovery

The discovery work was conducted with real stakeholders during client engagement meetings. The engagement ran in weekly working meetings, where the analyst presented the current state of the report and received feedback from stakeholders. Decisions that change the model or a metric are recorded in `06-decisions.md`.

Note: under the signed NDA, the public artifacts show the method without disclosing client-identifying information, and the real-data working model remains private. The published model, screenshots and examples use generated rows with the same schema and process shape. The interviews and stakeholders were real, but the published rows are generated and identifying details are redacted.

## Stakeholders

| Role           | Interests                                                        | Decisions                                                                 |
| -------------- | ---------------------------------------------------------------- | ------------------------------------------------------------------------- |
| Business owner | Revenue and profit, brand and model performance, support backlog | Scope, priorities and final sign-off                                      |
| Head engineer  | Data access, definitions and feasibility                         | Data-source changes; can contribute perspective on technical requirements |
| Analyst (me)   | Build and validate report                                        | Technical design; no business sign-off                                    |

## Discovery questions

These were the working questions for the interviews; the answers are summarized and redacted.

| Question                                    | Answer                                                                                                                                                        |
| ---------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Which decisions must the report support? | Brand, model and part-type performance; revenue and profit; a monthly summary dashboard was later added for direction.                                        |
| Which metrics?                           | Total Sales, Gross Revenue, Gross Profit, Total Profit, Total Orders, Kits Sold, Units Sold, Avg Shipping Cost, Customers, Full Refunds and Refund Rate.      |
| Which data?                              | Main tables: Orders, Products, BrandModels, ProductBrandModelRelation. Refunds and support tickets from a separate source of online marketplace data export. |
| What is currently out of scope?          | Multi-marketplace comparison, inventory optimisation, listing-level analysis and real-time refresh.                                                           |
| Who signs off?                           | The business owner                                                                                                                                            |
| When is the project phase finished?          | Every must-have requirement passes UAT; should-haves may be partial with sign-off; limitations are documented.                                                |
