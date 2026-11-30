# Metric definitions

The sales model has two grains. Price in the order table, with one row per `OrderID`; units and mix in the line fact, with one row per `SKU` per `OrderID`. 


| KPI               | Definition                                                  | Grain | Formula                                                                                                                                    |
| ----------------- | ----------------------------------------------------------- | ----- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| Total Sales       | What the customer paid, including tax and shipping          | Order | `SUM ( 'Order'[TotalCost] )`                                                                                                               |
| Gross Revenue     | Product revenue before tax and shipping                     | Order | `SUM ( 'Order'[ProductCost] )`                                                                                                             |
| Gross Profit      | Gross revenue subtracted by kit-adjusted manufacturing cost | Order | `[Gross Revenue] - SUMX ( OrderLine, OrderLine[Quantity] * RELATED ( 'Order'[OrderQuantity] ) * RELATED ( Products[ManufacturerPrice] ) )` |
| Total Profit      | Gross profit subtracted by marketplace processing fee       | Order | `[Gross Profit] * 0.968 - 0.5 * [Total Orders]`                                                                                            |
| Total Orders      | Distinct orders                                             | Order | `COUNTROWS ( 'Order' )`                                                                                                                    |
| Kits Sold         | Kits purchased                                              | Order | `SUM ( 'Order'[OrderQuantity] )`                                                                                                           |
| Units Sold        | Parts sold                                                  | Line  | `SUMX ( OrderLine, OrderLine[Quantity] * RELATED ( 'Order'[OrderQuantity] ) )`                                                             |
| Avg Shipping Cost | Mean shipping per order, non-blank                          | Order | `AVERAGEX ( 'Order', 'Order'[ShippingCost] )`                                                                                              |
| Customers         | Distinct buyers                                             | Order | `DISTINCTCOUNT ( 'Order'[CustomerKey] )`                                                                                                   |
| Full Refunds      | Orders with a full refund                                   | Order | `CALCULATE ( DISTINCTCOUNT ( 'Refund'[MarketplaceOrderID] ), 'Refund'[Status] = "full" )`                                                  |
| Refund Rate       | Matched full refunds ÷ orders                               | Order | `DIVIDE ( [Matched Full Refunds], [Total Orders] )`                                                                                        |


**Rolling windows.** Every last/previous card uses `Last Data Date = MAX ( 'Order'[CreatedAt] )`; the previous window is `[Last Data Date] - 30`. Both use `DATESINPERIOD` over `DateTable`.

## Support operations

The support page uses a separate ticket fact and a tag bridge. Only the measures shown on Support Operations are defined here.

| Support measure | Definition | Formula |
|---|---|---|
| Tickets | Conversations in the support fact | `COUNTROWS ( Ticket )` |
| New Backlog | Tickets with status New | `CALCULATE ( [Tickets], Ticket[Status] = "New" )` |
| Median Resolution Days | Median wall-clock days from start to last message, completed tickets | `MEDIANX ( FILTER ( Ticket, Ticket[Status] = "Completed" ), DATEDIFF ( Ticket[ConversationStartDate], Ticket[TimeOfLastMessage], MINUTE ) / 1440.0 )` |
| Waiting Customer % | Waiting-customer tickets ÷ all tickets | `DIVIDE ( CALCULATE ( DISTINCTCOUNT ( TicketTag[ID] ), TicketTag[Tag] = "WaitingOnCustomer" ), [Tickets] )` |
| Tickets by Tag | Distinct tickets per tag; total counts tag assignments, not tickets | `DISTINCTCOUNT ( TicketTag[ID] )` |
