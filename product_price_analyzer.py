products = [
    ("Laptop", 12_500_000),
    ("Mouse", 250_000),
    ("Keyboard", 750_000),
    ("Monitor", 4_200_000),
    ("Webcam", 850_000),
    ("USB Hub", 320_000),
]

THRESHOLD = 500_000

total = 0
max_price = 0
max_name = ""
min_price = float("inf")
min_name = ""

for name, price in products:
    total += price

    if price > max_price:
        max_price = price
        max_name = name

    if price < min_price:
        min_price = price
        min_name = name

    if price > THRESHOLD:
        print(f"- {name}: Rp {price:,}")

print(f"Total price: Rp {total:,}")
print(f"Most expensive: {max_name} - Rp {max_price:,}")
print(f"Cheapest: {min_name} - Rp {min_price:,}")