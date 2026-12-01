# Kita ingin menghitung berapa banyak huruf vokal
# dalam sebuah nama.

nama = "Citra"
jumlah_vokal = 0

# Setiap huruf dalam nama akan diperiksa satu per satu.
for huruf in nama:
    # Jika huruf termasuk vokal, tambahkan jumlah_vokal.
    if huruf in "aiueo":
        jumlah_vokal += 1

print(f"Nama: {nama}")
print(f"Jumlah huruf vokal: {jumlah_vokal}")

# Output:
# Nama: Citra
# Jumlah huruf vokal: 2