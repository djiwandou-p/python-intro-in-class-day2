shopping_list = ["Beras", "Telur", "Susu", "Kopi"]
prices = [50000, 25000, 18000, 35000]

total = 0

print("Daftar Belanja")
for index, item in enumerate(shopping_list, 1):
    price = prices[index - 1]
    total += price
    print(f"{index}. {item}: Rp {price:,}")

print(f"Total belanja: Rp {total:,}")