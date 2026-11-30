activities = ["Bangun tidur", "Sholat Subuh", "Olahraga", "Belajar Python", "Makan siang", "Sholat Dzuhur"]

print("Rutinitas harian:")
for nomer, activity in enumerate(activities, 1):
    print(f"{nomer}. {activity}")

print(f"Total aktivitas: {len(activities)}")