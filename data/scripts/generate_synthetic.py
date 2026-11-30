"""Generate a deterministic, privacy-safe synthetic order-to-support dataset.

The generator does not read client files. It encodes the schema and the
documented distributions, then writes CSV files and an SQLite copy under
``data/synthetic`` so a reviewer can inspect the data without opening Power BI.

Run:
    python3 data/scripts/generate_synthetic.py

The output is reproducible for a fixed SEED. The CSV files are the inputs for
the published PBIX; the SQLite file is for review and validation.
"""

from __future__ import annotations

import csv
import json
import math
import random
import sqlite3
from collections import Counter
from datetime import date, datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "data" / "synthetic"
SEED = 20261124
rng = random.Random(SEED)

ORDER_HEADERS = [
    "OrderID", "Marketplace", "Highlighted", "CreatedAt", "Status", "Quantity",
    "Listing", "BuyerName", "BuyerEmail", "ShippingCode", "OtherShippingCode",
    "ShippingEvents", "Notes", "ErrorMessage", "BrandModel", "Types",
    "CustomListing", "ListingTitle", "MarketplaceOrderID", "GroupID",
    "BuyerCountry", "ShippingCost", "ProductCost", "TotalCost", "Payout",
    "ProductsSold",
]
PRODUCT_HEADERS = [
    "ID", "Type", "Description", "Notes", "Supplier", "FormulaPrice",
    "Placeholder", "Translation", "Inventory", "ManualPrice", "ManufacturerPrice",
]
BRAND_HEADERS = ["Name", "Brand", "Model", "GroupID"]
RELATION_HEADERS = [
    "ProductID", "BrandModelName", "RoundedPart", "Translation", "Quantity",
    "Notes", "ProductFunction", "NumSales",
]
TICKET_HEADERS = [
    "ID", "TicketID", "MarketPlace", "Priority", "Tags", "Status",
    "ConversationStartDate", "TimeOfLastMessage",
]
REFUND_HEADERS = [
    "Order ID", "Date", "Quantity", "SKU", "Title", "Buyer Name", "Buyer GST ID",
    "Buyer Address 1", "Buyer Address 2", "Buyer City", "Buyer State",
    "Buyer Postal Code", "Buyer Country", "Buyer Phone", "Shipping Provider",
    "Shipping Service", "Shipping Cost", "Product Price", "Order Amount",
    "Order Subtotal", "Tax Amount", "Tax Rate", "Tax Remitting Country",
    "Tax Responsible Party", "Order Total", "Seller Cost", "Payment Method",
    "Paid Date", "Order Status", "Discount Code", "Storage Location",
    "Order Source", "Order Payout", "Payment Processing Fee",
    "GST on Payment Processing Fee", "Provincial Tax on Payment Processing Fee",
    "Cross Border Fee", "GST on Cross Border Fee",
    "Provincial Tax on Cross Border Fee", "Payout Currency Exchange Fee",
    "GST on Payout Currency Exchange Fee",
    "Provincial Tax on Payout Currency Exchange Fee", "Selling Fee",
    "GST on Selling Fee", "Provincial Tax on Selling Fee", "Bump Fee",
    "GST on Bump Fee", "Provincial Tax on Bump Fee", "0% Financing Fee",
    "GST on 0% Financing Fee", "Provincial Tax on 0% Financing Fee",
    "Provincial Tax Type", "Shipping Label Fee", "Trade-in for Cash Service",
    "Total Fees And Taxes", "Refund Status", "Refund Amount", "Listing Date",
    "Product Type", "Subcategory 1",
]

# Source cardinalities. The synthetic values are generated, not copied.
N_ORDERS = 3_464
N_LINES = 9_700
N_PRODUCTS = 805
N_BRAND_ROWS = 24_131          # source rows
N_BRAND_UNIQUE = 24_117        # after case-insensitive dedupe
N_BRIDGE = 44_085
N_REFUNDS = 3_638
N_TICKETS = 3_075
N_TICKET_TAGS = 3_106

ORDER_STATUS = [
    ("Old", 2855), ("Delivered", 389), ("Complete", 69), ("Ready", 65),
    ("Voided", 26), ("Postage Expired", 23), ("Received", 14),
    ("PaymentNotCleared", 9), ("Exception", 8), ("refunded", 4),
    ("In Transit", 1), ("Void Requested", 1),
]
QUANTITY_COUNTS = [(1, 3287), (2, 144), (3, 16), (4, 8), (5, 6), (6, 2), (10, 1)]
LINE_COUNTS = [(0, 19), (1, 907), (2, 711), (3, 728), (4, 578), (5, 325), (6, 134), (7, 50), (8, 12)]
PRODUCT_TYPES = [
    ("belt", 592), ("idler tire", 124), ("pinch roller", 53), ("sensor", 22),
    ("cam head", 6), ("bluetooth module", 2), ("e-clip / c-clip", 2),
    ("c-gear", 1), ("ribbon cable", 1), ("vu-meter bulbs", 1),
    ("tension band", 1),
]
TICKET_STATUS_YEAR = [
    ("New", 2016, 1), ("New", 2018, 2), ("New", 2019, 1), ("New", 2020, 6),
    ("New", 2021, 137), ("New", 2022, 254), ("New", 2023, 422),
    ("New", 2024, 1), ("New", 2025, 10), ("New", 2026, 29),
    ("Completed", 2022, 3), ("Completed", 2023, 52), ("Completed", 2024, 1403),
    ("Completed", 2025, 300), ("Completed", 2026, 139),
    ("In Progress", 2023, 1), ("In Progress", 2024, 53),
    ("In Progress", 2025, 100), ("In Progress", 2026, 161),
]
TICKET_STATUS_TAGS = {
    "Completed": [
        ('["WaitingOnCustomer"]', 1450), ('["WaitingOnShop"]', 438),
        ('["FAQ Responded", "WaitingOnCustomer"]', 8), ('["FAQ Responded"]', 1),
    ],
    "In Progress": [
        ('["WaitingOnCustomer"]', 161), ('["WaitingOnShop"]', 141),
        ('["FAQ Responded", "WaitingOnCustomer"]', 6),
        ('["FAQ Responded", "WaitingOnShop"]', 4),
        ('["WaitingOnRestock", "WaitingOnShop"]', 1),
        ('["WaitingOnCustomer","WaitingOnRestock"]', 1),
        ('["FAQ Responded"]', 1),
    ],
    "New": [
        ('["WaitingOnCustomer"]', 596), ('["WaitingOnShop"]', 244),
        ('["FAQ Responded"]', 12), ('["FAQ Responded", "WaitingOnShop"]', 11),
    ],
}


def repeated(pairs):
    return [value for value, count in pairs for _ in range(count)]


def write_csv(name, headers, rows):
    path = OUT / name
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=headers, extrasaction="ignore", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    return path


def write_sqlite(tables):
    path = OUT / "order-support.synthetic.db"
    if path.exists():
        path.unlink()
    con = sqlite3.connect(path)
    try:
        for name, headers, rows in tables:
            cols = ", ".join(f'"{c}" TEXT' for c in headers)
            con.execute(f'CREATE TABLE "{name}" ({cols})')
            placeholders = ", ".join("?" for _ in headers)
            con.executemany(
                f'INSERT INTO "{name}" VALUES ({placeholders})',
                [[str(r.get(c, "")) for c in headers] for r in rows],
            )
        con.commit()
    finally:
        con.close()
    return path


def make_products():
    types = repeated(PRODUCT_TYPES)
    rng.shuffle(types)
    products = []
    placeholder_names = ["Placeholder for Idler Tire", "Idler Tire", "Fabric Belt",
                         "Sensor", "Pinch Roller", "Cam Head", "Wire Belt"]
    for i, ptype in enumerate(types, 1):
        inventory = None if i <= 452 else (0 if i <= 478 else rng.randint(1, 120))
        placeholder = rng.choice(placeholder_names) if i <= 182 else ""
        manufacturer = round(rng.uniform(1.25, 9.5), 2)
        manual = 0.0 if rng.random() < 0.6 else round(rng.uniform(5, 29), 2)
        products.append({
            "ID": f"SKU-{i:04d}",
            "Type": ptype,
            "Description": f"Synthetic {ptype} part {i:04d}",
            "Notes": "",
            "Supplier": f"Supplier {rng.randint(1, 12):02d}",
            "FormulaPrice": 0.0,
            "Placeholder": placeholder,
            "Translation": "",
            "Inventory": "" if inventory is None else inventory,
            "ManualPrice": manual,
            "ManufacturerPrice": manufacturer,
        })
    return products


def make_brand_models():
    rows = []
    brands = [f"Brand {i:03d}" for i in range(1, 161)]
    for i in range(1, N_BRAND_UNIQUE + 1):
        brand = brands[(i - 1) % len(brands)]
        model = f"Model {i:05d}"
        rows.append({"Name": f"{brand} {model}", "Brand": brand, "Model": model,
                     "GroupID": f"GRP-{rng.randint(1, 700):03d}"})
    # Fourteen case variants reproduce the source's case-insensitive duplicates.
    for i in range(14):
        base = rows[i]
        rows.append({"Name": base["Name"].lower(), "Brand": base["Brand"],
                     "Model": base["Model"], "GroupID": base["GroupID"]})
    return rows


def make_bridge(products, brand_rows):
    product_ids = [p["ID"] for p in products]
    brand_names = [r["Name"] for r in brand_rows[:N_BRAND_UNIQUE]]
    rows = []
    seen = set()
    # 44,081 valid pairs, then four unmatched names.
    while len(rows) < N_BRIDGE - 4:
        pid = rng.choice(product_ids)
        name = rng.choice(brand_names)
        key = (pid, name)
        if key in seen:
            continue
        seen.add(key)
        rows.append({
            "ProductID": pid,
            "BrandModelName": name,
            "RoundedPart": f"R-{rng.randint(1, 9999):04d}",
            "Translation": "",
            "Quantity": rng.randint(1, 5),
            "Notes": "",
            "ProductFunction": rng.choice(["Belt", "Roller", "Sensor", "Idler", "Other"]),
            "NumSales": rng.randint(0, 60),
        })
    for i, pid in enumerate(rng.sample(product_ids, 4), 1):
        rows.append({
            "ProductID": pid,
            "BrandModelName": f"Unmatched Brand {i}",
            "RoundedPart": f"R-{i:04d}",
            "Translation": "",
            "Quantity": 1,
            "Notes": "",
            "ProductFunction": "Other",
            "NumSales": 0,
        })
    return rows


def synthetic_order_date():
    start = date(2020, 12, 19)
    end = date(2026, 10, 31)
    return start + timedelta(days=rng.randint(0, (end - start).days))


def order_timestamp(d):
    dt = datetime.combine(d, datetime.min.time()) + timedelta(
        hours=rng.randint(8, 20), minutes=rng.randint(0, 59), seconds=rng.randint(0, 59)
    )
    return dt.strftime("%Y-%m-%dT%H:%M:%S-05:00")


def make_orders(products, brand_rows):
    product_by_id = {p["ID"]: p for p in products}
    product_ids = list(product_by_id)
    brand_names = [r["Name"] for r in brand_rows[:N_BRAND_UNIQUE]]
    order_brands = rng.sample(brand_names, 980)

    quantities = repeated(QUANTITY_COUNTS)
    line_counts = repeated(LINE_COUNTS)
    statuses = repeated(ORDER_STATUS)
    customer_names = [f"Synthetic Buyer {i:04d}" for i in range(1, 2_941)]
    names = customer_names + [rng.choice(customer_names) for _ in range(N_ORDERS - len(customer_names))]
    rng.shuffle(quantities)
    rng.shuffle(line_counts)
    rng.shuffle(statuses)
    rng.shuffle(names)

    orders = []
    order_lines = []
    for i in range(1, N_ORDERS + 1):
        kit_qty = quantities[i - 1]
        n_lines = line_counts[i - 1]
        skus = rng.sample(product_ids, n_lines)
        sold = {}
        line_types = []
        manufacturing = 0.0
        for sku in skus:
            per_kit = 1 if rng.random() < 0.82 else (2 if rng.random() < 0.8 else 3)
            sold[sku] = per_kit
            p = product_by_id[sku]
            line_types.append(p["Type"])
            manufacturing += per_kit * kit_qty * p["ManufacturerPrice"]
            order_lines.append({"OrderID": i, "SKU": sku, "Quantity": per_kit})
        shipping = round(rng.uniform(4.5, 24.0), 2)
        product_cost = round(manufacturing * rng.uniform(3.4, 4.8) + (5 if n_lines else 0), 2)
        total_cost = round(product_cost + shipping + product_cost * 0.08, 2)
        order_date = synthetic_order_date()
        orders.append({
            "OrderID": i,
            "Marketplace": "Marketplace",
            "Highlighted": 1 if rng.random() < 0.08 else 0,
            "CreatedAt": order_timestamp(order_date),
            "Status": statuses[i - 1],
            "Quantity": kit_qty,
            "Listing": f"LST-{i:05d}",
            "BuyerName": names[i - 1],
            "BuyerEmail": "",
            "ShippingCode": "Standard",
            "OtherShippingCode": "",
            "ShippingEvents": "",
            "Notes": "",
            "ErrorMessage": "",
            "BrandModel": rng.choice(order_brands),
            "Types": "|".join(line_types),
            "CustomListing": "",
            "ListingTitle": f"Synthetic listing {i:05d}",
            "MarketplaceOrderID": str(90_000_000 + i),
            "GroupID": f"GRP-{rng.randint(1, 700):03d}",
            "BuyerCountry": rng.choice(["CA", "US"]),
            "ShippingCost": shipping,
            "ProductCost": product_cost,
            "TotalCost": total_cost,
            "Payout": "" if rng.random() < 0.841 else round(total_cost * 0.8, 2),
            "ProductsSold": json.dumps(sold, separators=(",", ":")),
        })
    return orders, order_lines


def make_refunds(orders):
    matched = []
    full_ids = rng.sample([o["OrderID"] for o in orders], 257)
    remaining = [o["OrderID"] for o in orders if o["OrderID"] not in set(full_ids)]
    partial_ids = rng.sample(remaining, 45)
    full_set = set(full_ids)
    partial_set = set(partial_ids)
    by_id = {o["OrderID"]: o for o in orders}
    for o in orders:
        oid = o["OrderID"]
        if oid in full_set:
            status = "full"
            amount = o["TotalCost"]
        elif oid in partial_set:
            status = "partial"
            amount = round(o["TotalCost"] * rng.uniform(0.2, 0.8), 2)
        else:
            status = ""
            amount = 0.0
        matched.append({
            "Order ID": o["MarketplaceOrderID"],
            "Date": o["CreatedAt"][:10],
            "Refund Status": status,
            "Refund Amount": f"C${amount:.2f}" if status else "C$0.0",
        })
    unmatched = []
    for i in range(174):
        status = "full" if i < 11 else ""
        amount = round(rng.uniform(20, 150), 2) if status else 0.0
        unmatched.append({
            "Order ID": str(80_000_000 + i),
            "Date": synthetic_order_date().isoformat(),
            "Refund Status": status,
            "Refund Amount": f"C${amount:.2f}" if status else "C$0.0",
        })
    return matched, unmatched


def make_tickets():
    specs = []
    for status, tag_pairs in TICKET_STATUS_TAGS.items():
        tags = repeated(tag_pairs)
        specs.extend((status, tag) for tag in tags)
    by_status = {s: [] for s in TICKET_STATUS_TAGS}
    for status, tag in specs:
        by_status[status].append(tag)
    for status in by_status:
        rng.shuffle(by_status[status])
    priorities = repeated([("Low", 3070), ("High", 3), ("Medium", 2)])
    rng.shuffle(priorities)

    rows = []
    used = {s: 0 for s in by_status}
    for status, year, count in TICKET_STATUS_YEAR:
        for _ in range(count):
            tags = by_status[status][used[status]]
            used[status] += 1
            start = date(year, rng.randint(1, 12), rng.randint(1, 28))
            if year == 2016:
                start = date(2016, 8, 28)
            if year == 2025:
                start = date(2025, rng.randint(1, 12), rng.randint(1, 28))
            if year == 2026:
                start = date(2026, rng.randint(1, 10), rng.randint(1, 28))
            if status == "Completed":
                # Calibrated to the source: median 1.6 days, p90 36.8, capped at 917.
                days = min(rng.lognormvariate(math.log(1.6), (math.log(36.8) - math.log(1.6)) / 1.2815515655446004), 917.0)
            elif status == "In Progress":
                # Calibrated to the source: median 14.9 days, p90 64.8, capped at 611.
                days = min(rng.lognormvariate(math.log(14.9), (math.log(64.8) - math.log(14.9)) / 1.2815515655446004), 611.0)
            else:
                days = rng.uniform(0, 30)
            last = datetime.combine(start, datetime.min.time()) + timedelta(days=days,
                                                                           hours=rng.randint(0, 12))
            last = min(last, datetime(2026, 10, 31, 23, 59, 59))
            rows.append({
                "ID": len(rows) + 1,
                "TicketID": f"tck-{len(rows) + 1:06d}",
                "MarketPlace": "Marketplace",
                "Priority": priorities[len(rows)],
                "Tags": tags,
                "Status": status,
                "ConversationStartDate": start.strftime("%Y-%m-%dT%H:%M:%S-05:00"),
                "TimeOfLastMessage": last.strftime("%Y-%m-%dT%H:%M:%S-05:00"),
            })
    return rows


def ticket_tag_rows(tickets):
    rows = []
    for t in tickets:
        for tag in json.loads(t["Tags"]):
            rows.append({"ID": t["ID"], "Tag": tag})
    return rows


def validate(orders, lines, products, brands, bridge, refunds, unmatched_refunds,
             tickets, tag_rows):
    assert len(orders) == N_ORDERS
    assert len(lines) == N_LINES
    assert len(products) == N_PRODUCTS
    assert len(brands) == N_BRAND_ROWS
    assert len({b["Name"].upper().strip() for b in brands}) == N_BRAND_UNIQUE
    assert len(bridge) == N_BRIDGE
    assert sum(1 for b in bridge if b["BrandModelName"].startswith("Unmatched Brand")) == 4
    assert len(refunds) == N_ORDERS
    assert len(refunds) + len(unmatched_refunds) == N_REFUNDS
    assert len(unmatched_refunds) == 174
    assert sum(1 for r in refunds if r["Refund Status"] == "full") == 257
    assert sum(1 for r in refunds + unmatched_refunds if r["Refund Status"] == "full") == 268
    assert sum(1 for r in refunds if r["Refund Status"] == "") == 3_162
    assert len(tickets) == N_TICKETS
    assert len(tag_rows) == N_TICKET_TAGS
    assert sum(1 for t in tickets if t["Status"] == "New") == 863
    assert sum(1 for r in tag_rows if r["Tag"] == "WaitingOnCustomer") == 2_222
    assert sum(1 for r in tag_rows if r["Tag"] == "WaitingOnShop") == 839
    assert len({o["BuyerName"] for o in orders}) == 2_940
    assert len({o["MarketplaceOrderID"] for o in orders}) == N_ORDERS
    assert all(0 <= len(json.loads(o["ProductsSold"])) <= 8 for o in orders)
    assert sum(1 for o in orders if not json.loads(o["ProductsSold"])) == 19
    assert sum(len(json.loads(o["ProductsSold"])) for o in orders) == N_LINES
    product_ids = {p["ID"] for p in products}
    order_ids = {o["OrderID"] for o in orders}
    assert all(l["SKU"] in product_ids for l in lines)
    assert all(l["OrderID"] in order_ids for l in lines)
    assert all(r["Order ID"] in {o["MarketplaceOrderID"] for o in orders} for r in refunds)
    print("Rows:", {
        "orders": len(orders), "lines": len(lines), "products": len(products),
        "brand_rows": len(brands), "bridge": len(bridge),
        "refund_rows": len(refunds) + len(unmatched_refunds),
        "tickets": len(tickets), "ticket_tags": len(tag_rows),
    })
    print("Status:", Counter(o["Status"] for o in orders))
    print("Ticket status:", Counter(t["Status"] for t in tickets))
    print("Tag counts:", Counter(r["Tag"] for r in tag_rows))


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    products = make_products()
    brands = make_brand_models()
    bridge = make_bridge(products, brands)
    orders, lines = make_orders(products, brands)
    matched_refunds, unmatched_refunds = make_refunds(orders)
    tickets = make_tickets()
    ticket_tags = ticket_tag_rows(tickets)
    validate(orders, lines, products, brands, bridge, matched_refunds,
             unmatched_refunds, tickets, ticket_tags)

    # Model-table CSVs
    write_csv("Orders.csv", ORDER_HEADERS, orders)
    write_csv("OrderLine.csv", ["OrderID", "SKU", "Quantity"], lines)
    write_csv("Products.csv", PRODUCT_HEADERS, products)
    write_csv("BrandModels.csv", BRAND_HEADERS, brands)
    write_csv("ProductBrandModelRelation.csv", RELATION_HEADERS, bridge)
    write_csv("Tickets.csv", TICKET_HEADERS, tickets)
    write_csv("TicketTag.csv", ["ID", "Tag"], ticket_tags)

    # Refund source CSV: 60 columns, only the four selected by the model are populated.
    refund_rows = []
    for r in matched_refunds + unmatched_refunds:
        row = {h: "" for h in REFUND_HEADERS}
        row.update(r)
        refund_rows.append(row)
    write_csv("RefundsExport.csv", REFUND_HEADERS, refund_rows)

    write_csv("Refund.csv", ["MarketplaceOrderID", "Date", "Status", "Amount"],
              [{"MarketplaceOrderID": r["Order ID"], "Date": r["Date"],
                "Status": r["Refund Status"], "Amount": r["Refund Amount"]}
               for r in refund_rows])
    customer_rows = [{"CustomerKey": i} for i in range(1, 2_941)]
    write_csv("Customer.csv", ["CustomerKey"], customer_rows)

    tables = [
        ("Orders", ORDER_HEADERS, orders),
        ("OrderLine", ["OrderID", "SKU", "Quantity"], lines),
        ("Products", PRODUCT_HEADERS, products),
        ("BrandModels", BRAND_HEADERS, brands),
        ("ProductBrandModelRelation", RELATION_HEADERS, bridge),
        ("RefundsExport", REFUND_HEADERS, refund_rows),
        ("Refund", ["MarketplaceOrderID", "Date", "Status", "Amount"],
         [{"MarketplaceOrderID": r["Order ID"], "Date": r["Date"],
           "Status": r["Refund Status"], "Amount": r["Refund Amount"]} for r in refund_rows]),
        ("Tickets", TICKET_HEADERS, tickets),
        ("TicketTag", ["ID", "Tag"], ticket_tags),
        ("Customer", ["CustomerKey"], customer_rows),
    ]
    write_sqlite(tables)
    print("Wrote", OUT)
    print("SQLite:", OUT / "order-support.synthetic.db")


if __name__ == "__main__":
    main()
