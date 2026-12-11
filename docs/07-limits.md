# Limitations and recommendations

This document records data and process gaps and the actions to close them. 


| Limitation                                                                  | Recommended action                                                                                        | BPMN step                 |
| --------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------- | ------------------------- |
| The `New` ticket backlog is concentrated in older years, not recent intake. | Verify the data source; confirm, close or merge older `New` tickets; set a backlog-age threshold.            | `Triage` / `Open ticket`  |
| Most waiting tickets are waiting on customer action (possibly out of date). | Verify the data source first, then create a customer follow-up queue if necessary.                                  | `Wait on customer / shop` |
| Tickets have no order or customer key.                                      | Update the data source, merge/add a nullable `OrderID` at ticket creation and backfill where possible.        | `Open ticket`             |
| Order status is a mutable field with no event history.                      | Add an order-status event table with timestamp and source.                                                | `Record order`            |
| Inventory is currently a placeholder snapshot.                              | Update the data source, add inventory movements or reservations with product, quantity, reason and timestamp. | `Prepare order`           |
| Delivery information is not currently captured.                                 | Capture carrier and delivery events keyed to the order.                                                   | `Deliver order`           |
| Tags describe waiting states, not issue categories.                         | Add an issue-category field; do not treat tags as topics.                                                 | `Triage`                  |
| The data is synthetic and cannot support business operations.               | Label this copy as synthetic for public showcase, switch to original data source for client presentation. | `—`                       |
