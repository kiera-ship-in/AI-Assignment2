# -----------------------------
# PART 8: SUMMARY
# -----------------------------

students = [
    {"name": "Awa", "test": 18, "assignment": 15},
    {"name": "Fatou", "test": 12, "assignment": 10},
    {"name": "Lamin", "test": 20, "assignment": 14}
]

scores = []

passed = 0
failed = 0

for s in students:
    total = s["test"] + s["assignment"]
    scores.append(total)

    if total >= 25:
        passed += 1
    else:
        failed += 1

print("Total:", len(students))
print("Average:", sum(scores)/len(scores))
print("Highest:", max(scores))
print("Lowest:", min(scores))
print("Passed:", passed)
print("Failed:", failed)