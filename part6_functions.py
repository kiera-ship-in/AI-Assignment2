# -----------------------------
# PART 6: FUNCTIONS
# -----------------------------

def final_score(test, assignment):
    return test + assignment

def grade(score):
    if score >= 30:
        return "A"
    elif score >= 25:
        return "B"
    else:
        return "C"

def attendance_check(att):
    return "Low" if att < 75 else "Good"

def report(name, test, assignment, attendance):
    score = final_score(test, assignment)
    print(name, score, grade(score), attendance_check(attendance))

report("Awa", 18, 15, 90)