import csv

restock_report = []

with open("stock.csv","r") as file:

    stock_data = csv.DictReader(file)

    for product in stock_data:
        item = product["Item"]
        quantity = int(product["Current Quantity"])
        threshold = int(product["Reorder Threshold"])

        if quantity < threshold:
            need_to_order = threshold - quantity
            if quantity < (threshold * 0.25):
                 priority = "Critical"
            else:
                 priority = "Low"

            restock_report.append({"Item": item,
                                   "Current Quantity": quantity,
                                   "Reorder Threshold": threshold,                                                                                                              
                                   "Need to Order": need_to_order,
                                   "Priority": priority
                                   })

with open("restock_report.csv", "w", newline="") as report:

    fieldnames = ["Item", "Current Quantity", "Reorder Threshold", "Need to Order","Priority"]

    csv_writer = csv.DictWriter(report, fieldnames=fieldnames)

    csv_writer.writeheader()

    csv_writer.writerows(restock_report)

print("Restock report generated successfully!")

print("\n========== EMAIL ALERT ==========")
print("Subject: Warehouse Restock Alert\n")

print("Dear Warehouse Manager,\n")
print("The following items are running low in stock and require restocking:\n")

for product in restock_report:
    print(
        f"- {product['Item']} "
        f"[{product['Priority']}] "
        f"(Current: {product['Current Quantity']}, "
        f"Threshold: {product['Reorder Threshold']}, "
        f"Order: {product['Need to Order']})"
    )

print("\nPlease arrange the required stock as soon as possible.")
print("\nRegards,")
print("Inventory Management System")