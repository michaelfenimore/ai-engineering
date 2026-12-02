course: str = "AI Engineer"
total_days: int = 60
complete_days: int = 1

progress = (complete_days / total_days) * 100
print(f"Course: {course}")
print(f"Days: {complete_days} of {total_days}")
print(f"Progress: {progress:.2f}%")
