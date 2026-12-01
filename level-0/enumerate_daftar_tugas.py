# =====================================================
# Contoh 4: For loop dengan enumerate()
# =====================================================
# enumerate() memberikan dua informasi sekaligus:
# 1. Nomor urut
# 2. Isi item dari daftar

daftar_tugas = ["Bangun tidur", "Sarapan", "Belajar Python", "Olahraga"]

# Angka 1 artinya penomoran dimulai dari 1.
# Tanpa angka 1, Python biasanya mulai dari 0.
for nomor, tugas in enumerate(daftar_tugas, 1):
    print(f"{nomor}. {tugas}")

# Output:
# 1. Bangun tidur
# 2. Sarapan
# 3. Belajar Python
# 4. Olahraga