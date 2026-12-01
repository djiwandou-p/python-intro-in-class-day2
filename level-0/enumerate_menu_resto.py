# Kita ingin menampilkan menu restoran dengan nomor pesanan.

menu = ["Nasi Goreng", "Mie Ayam", "Es Teh", "Es Jeruk"]

print("Menu Restoran")
print("-" * 20)

for nomor, makanan in enumerate(menu, 1):
    print(f"{nomor}. {makanan}")

# Output:
# Menu Restoran
# --------------------
# 1. Nasi Goreng
# 2. Mie Ayam
# 3. Es Teh
# 4. Es Jeruk