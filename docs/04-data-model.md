# Data model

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

## Modeling choices/limitations

- Orders and refunds cover 2020-12-19 to 2026-10-31; tickets cover 2016-08-28 to 2026-10-31.
- `OrderQuantity` is the number of kits. `ProductsSold` is parts per kit, so parts and manufacturing cost multiply by kit count.
- `Customer` stores only a surrogate key. Names, emails, addresses, ticket bodies and assignee fields are excluded.
- `_Measures` is a one-row measure container; it has no relationships or business data.
- Support uses `Ticket` and `TicketTag` directly. It has no order key, so support cannot be attributed to products or customers.