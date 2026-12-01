# =====================================================
# Contoh 2: For loop dengan range()
# =====================================================
# range() dipakai ketika kita ingin mengulang angka.
# range(1, 6) menghasilkan angka: 1, 2, 3, 4, 5.
# Angka 6 TIDAK ikut, karena batas akhir bersifat exclusive.

for angka in range(1, 6):
    print(f"Hari ke-{angka}")

# Output:
# Hari ke-1
# Hari ke-2
# Hari ke-3
# Hari ke-4
# Hari ke-5