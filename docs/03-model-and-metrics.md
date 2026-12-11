# Model and metrics

## Data model

The published report uses synthetic generated data with the same schema and process shape as the real client database. The sales model has two fact grains, an order header and an order line; support is a separate fact.

![Data model](../screenshots/Data%20Model.png)

## Tables


| Table               | Grain                             | Rows   | Key                            |
| ------------------- | --------------------------------- | ------: | ------------------------------ |
| `Order`             | One row per order                 | 3,464  | `OrderID`                      |
| `OrderLine`         | One row per order × SKU           | 9,700  | `OrderID` + `SKU`              |
| `Products`          | One row per product               | 805    | `ID`                           |
| `Customer`          | One row per synthetic buyer       | 2,940  | `CustomerKey`                  |
| `Refund`            | One row per marketplace order     | 3,638  | `MarketplaceOrderID`           |
| `DateTable`         | One row per day                   | 4,018  | `Date`                         |
| `BrandModel`        | One row per brand model           | 24,117 | `Name`                         |
| `BrandModelProduct` | One row per brand model × product | 44,085 | `BrandModelName` + `ProductID` |
| `Ticket`            | One row per conversation          | 3,075  | `ID`                           |
| `TicketTag`         | One row per ticket × tag          | 3,106  | `ID` + `Tag`                   |


Row counts are generator fixtures, not business findings.

## Relationships

- `DateTable[Date]` one-to-many `Order[CreatedDate]`; the calendar covers 2016-01-01 to 2026-12-31.
- `Customer[CustomerKey]` and `BrandModel[Name]` each filter `Order`.
- `OrderLine` is many-to-one to `Order` and `Products`.
- `Order` is one-to-one with `Refund` on `MarketplaceOrderID`; 174 refund rows have no matching order.
- `BrandModelProduct` is a bridge from `Products` and `BrandModel`; four rows reference absent brand names.
- `TicketTag` is many-to-one to `Ticket`. The support pair has no relationship to the sales model or `DateTable`.

All relationships are single-direction except the one-to-one refund link, which Power BI exposes as bidirectional.

## Metric definitions

The sales model has two grains. Price in the `Order` table, with one row per `OrderID`; units and mix in the `Orderline` fact table, with one row per `SKU` per `OrderID`. 


| KPI               | Definition                                                  | Grain     | Formula                                                                                                                                    |
| ----------------- | ----------------------------------------------------------- | --------- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| Total Sales       | What the customer paid, including tax and shipping          | Order     | `SUM ( 'Order'[TotalCost] )`                                                                                                               |
| Gross Revenue     | Product revenue before tax and shipping                     | Order     | `SUM ( 'Order'[ProductCost] )`                                                                                                             |
| Gross Profit      | Gross revenue subtracted by kit-adjusted manufacturing cost | Order     | `[Gross Revenue] - SUMX ( OrderLine, OrderLine[Quantity] * RELATED ( 'Order'[OrderQuantity] ) * RELATED ( Products[ManufacturerPrice] ) )` |
| Total Profit      | Gross profit subtracted by marketplace processing fee       | Order     | `[Gross Profit] * 0.968 - 0.5 * [Total Orders]`                                                                                            |
| Total Orders      | Distinct orders                                             | Order     | `COUNTROWS ( 'Order' )`                                                                                                                    |
| Kits Sold         | Kits purchased                                              | Order     | `SUM ( 'Order'[OrderQuantity] )`                                                                                                           |
| Units Sold        | Parts sold                                                  | OrderLine | `SUMX ( OrderLine, OrderLine[Quantity] * RELATED ( 'Order'[OrderQuantity] ) )`                                                             |
| Avg Shipping Cost | Mean shipping per order, non-blank                          | Order     | `AVERAGEX ( 'Order', 'Order'[ShippingCost] )`                                                                                              |
| Customers         | Distinct buyers                                             | Order     | `DISTINCTCOUNT ( 'Order'[CustomerKey] )`                                                                                                   |
| Full Refunds      | Orders with a full refund                                   | Order     | `CALCULATE ( DISTINCTCOUNT ( 'Refund'[MarketplaceOrderID] ), 'Refund'[Status] = "full" )`                                                  |
| Refund Rate       | Matched full refunds ÷ orders                               | Order     | `DIVIDE ( [Matched Full Refunds], [Total Orders] )`                                                                                        |


**Rolling windows.** Every last/previous card uses `Last Data Date = MAX ( 'Order'[CreatedAt] )`; the previous window is `[Last Data Date] - 30`. Both use `DATESINPERIOD` over `DateTable`.

## Support operations

The support page uses a separate ticket fact and a tag bridge. Only the measures shown on Support Operations are defined here.


| Support measure        | Definition                                                           | Formula                                                                                                                                               |
| ---------------------- | -------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
| Tickets                | Conversations in the support fact                                    | `COUNTROWS ( Ticket )`                                                                                                                                |
| New Backlog            | Tickets with status New                                              | `CALCULATE ( [Tickets], Ticket[Status] = "New" )`                                                                                                     |
| Median Resolution Days | Median wall-clock days from start to last message, completed tickets | `MEDIANX ( FILTER ( Ticket, Ticket[Status] = "Completed" ), DATEDIFF ( Ticket[ConversationStartDate], Ticket[TimeOfLastMessage], MINUTE ) / 1440.0 )` |
| Waiting Customer %     | Waiting-customer tickets ÷ all tickets                               | `DIVIDE ( CALCULATE ( DISTINCTCOUNT ( TicketTag[ID] ), TicketTag[Tag] = "WaitingOnCustomer" ), [Tickets] )`                                           |
| Tickets by Tag         | Distinct tickets per tag; total counts tag assignments, not tickets  | `DISTINCTCOUNT ( TicketTag[ID] )`                                                                                                                     |


## Modeling choices/limitations

- Orders and refunds cover 2020-12-19 to 2026-10-31; tickets cover 2016-08-28 to 2026-10-31.
- `OrderQuantity` is the number of kits. `ProductsSold` is parts per kit, so parts and manufacturing cost multiply by kit count.
- `Customer` stores only a surrogate key. Names, emails, addresses, ticket bodies and assignee fields are excluded.
- `_Measures` is a one-row measure container; it has no relationships or business data.
- Support uses `Ticket` and `TicketTag` directly. It has no order key, so support cannot be attributed to products or customers.