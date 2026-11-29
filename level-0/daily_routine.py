activities = ["Bangun tidur", "Olahraga", "Belajar Python", "Makan siang"]

print("Rutinitas harian:")
for number, activity in enumerate(activities, 1):
    print(f"{number}. {activity}")

print(f"Total aktivitas: {len(activities)}")