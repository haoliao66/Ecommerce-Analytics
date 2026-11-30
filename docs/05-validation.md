# Validation

For the purposes of technical validation (for business requirement tests, see [07-uat.md](http://07-uat.md) ):


| Check                  | Status | Evidence and next action                                                                                                                                      |
| ---------------------- | ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Keys and relationships | Pass   | The data generator script asserts foreign keys; the saved model has the expected order, product, customer, brand, refund and ticket-tag relationships.        |
| Date relationship      | Pass   | Data range selection auto-updates and is reflected in all cards and graphs.                                                                                   |
| Sales measures         | Pass   | `Total Sales`, `Gross Revenue`, `Gross Profit` and `Total Profit` use the documented formulas and order grain.                                                |
| Volume measures        | Pass   | `Kits Sold` sums order quantity; `Units Sold` multiplies line quantity by kit quantity.                                                                       |
| Refund measures        | Pass   | The refund relationship is one-to-one; `Full Refunds` filters full status; `Matched Full Refunds` requires an order; `Refund Rate` uses matched full refunds. |
| Support measures       | Pass   | Ticket, status and tag measures use the documented filters; resolution and backlog age use ticket timestamps.                                                 |

