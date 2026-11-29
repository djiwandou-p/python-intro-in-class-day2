def clean_inventory(items):
    valid_items = []

    for item in items:
        if not isinstance(item, dict):
            continue

        name = item.get("name")
        stock = item.get("stock")

        if not name or not isinstance(stock, int) or stock < 0:
            continue

        valid_items.append(item)

    return valid_items


def build_low_stock_report(items, threshold):
    report = []

    for item in clean_inventory(items):
        if item["stock"] < threshold:
            report.append(item)

    return report


if __name__ == "__main__":
    inventory = [
        {"name": "Laptop", "stock": 15},
        {"name": "Mouse", "stock": 4},
        {"name": "Keyboard", "stock": -1},
        "invalid-data",
        {"name": "USB Hub", "stock": 7},
    ]

    report = build_low_stock_report(inventory, threshold=10)

    for item in report:
        print(f"{item['name']}: {item['stock']} left")