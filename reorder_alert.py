import csv

input_file = "stock.csv"
output_file = "restock_report.csv"

restock_list = []

try:
    with open(input_file, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            try:
                item = row["item name"]
                quantity = int(row["current quantity"])
                threshold = int(row["reorder threshold"])

                if quantity < threshold:

                    if quantity == 0:
                        priority = "Critical"
                    else:
                        priority = "Low"

                    restock_list.append({
                        "Item": item,
                        "Current Quantity": quantity,
                        "Threshold": threshold,
                        "Priority": priority
                    })

            except ValueError:
                print("Skipping a row because of invalid data.")

except FileNotFoundError:
    print("stock.csv file not found.")
    exit()

print("\n========== RESTOCK REPORT ==========\n")

if len(restock_list) == 0:
    print("All items have enough stock.")
else:
    for item in restock_list:
        print(f"Item : {item['Item']}")
        print(f"Current Stock : {item['Current Quantity']}")
        print(f"Threshold : {item['Threshold']}")
        print(f"Priority : {item['Priority']}")
        print("-" * 30)

with open(output_file, "w", newline="", encoding="utf-8") as file:
    fields = ["Item", "Current Quantity", "Threshold", "Priority"]

    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()
    writer.writerows(restock_list)

print(f"\nRestock report saved as '{output_file}'.")