# -----------------------------
# PART 4: CONDITIONALS
# -----------------------------

student = {"name": "Awa", "test": 18, "assignment": 15, "attendance": 90}

pass_mark = 25

final_score = student["test"] + student["assignment"]

if final_score >= pass_mark:
    print("PASS")
else:
    print("FAIL")

if student["attendance"] < 75:
    print("Low Attendance")

if final_score >= 30 and student["attendance"] >= 85:
    print("EXCELLENT")