# =====================================================
# Contoh 1: For loop untuk membaca isi daftar belanja
# =====================================================
# Kita punya daftar barang yang ingin dibeli.
# For loop akan mengambil satu barang satu per satu,
# lalu mencetaknya ke layar.

daftar_belanja = ["beras", "telur", "susu", "kopi"]

# Kata "barang" adalah nama variabel sementara.
# Setiap putaran loop, "barang" berisi satu item dari daftar.
for barang in daftar_belanja:
    print(f"Belanja: {barang}")

# Output:
# Belanja: beras
# Belanja: telur
# Belanja: susu
# Belanja: kopi