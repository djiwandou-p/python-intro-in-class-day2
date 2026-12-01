inventory = [
    {"name": "Laptop", "stock": 15, "discontinued": False},
    {"name": "Mouse", "stock": 4, "discontinued": False},
    {"name": "Webcam", "stock": 0, "discontinued": True},
    {"name": "USB Hub", "stock": 7, "discontinued": False},
]

RESTOCK_THRESHOLD = 10
items_to_restock = 0

print("Low-Stock Report")
print(f"Restock threshold: {RESTOCK_THRESHOLD}")

for item in inventory:
    if item["discontinued"] and item["stock"] == 0:
        continue

    if item["stock"] < RESTOCK_THRESHOLD:
        print(f"- {item['name']}: {item['stock']} left")
        items_to_restock += 1

print(f"Items to restock: {items_to_restock}")