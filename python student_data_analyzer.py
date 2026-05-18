# ==================================================
# STUDENT DATA ANALYZER - FINAL PROJECT
# ==================================================

import statistics
import random

# --------------------------------------------------
# PART 1: VARIABLES
# --------------------------------------------------

course_name = "Introduction to Artificial Intelligence"
lecturer_name = "Mr. Jackson"
total_students = 7
pass_mark = 25

print("COURSE INFORMATION")
print("-------------------")
print("Course:", course_name)
print("Lecturer:", lecturer_name)
print("Total Students:", total_students)
print("Pass Mark:", pass_mark)


# --------------------------------------------------
# PART 2: DATA STRUCTURES
# --------------------------------------------------

student_names = ["Awa", "Fatou", "Lamin", "John", "Musa", "Sarah", "Mariama"]

ai_topics = ("Machine Learning", "Python", "Neural Networks")

cities = {"Banjul", "Kanifing", "Brikama"}

students = [
    {"name": "Awa", "age": 21, "test": 18, "assignment": 15, "attendance": 90, "city": "Banjul"},
    {"name": "Fatou", "age": 22, "test": 12, "assignment": 10, "attendance": 70, "city": "Brikama"},
    {"name": "Lamin", "age": 23, "test": 20, "assignment": 14, "attendance": 88, "city": "Kanifing"},
    {"name": "John", "age": 20, "test": 10, "assignment": 9, "attendance": 60, "city": "Banjul"},
    {"name": "Musa", "age": 24, "test": 17, "assignment": 12, "attendance": 80, "city": "Brikama"},
    {"name": "Sarah", "age": 21, "test": 19, "assignment": 15, "attendance": 92, "city": "Kanifing"},
    {"name": "Mariama", "age": 22, "test": 14, "assignment": 11, "attendance": 78, "city": "Banjul"}
]


# --------------------------------------------------
# PART 3: STRING INPUT + CASTING
# --------------------------------------------------

search_name = input("\nEnter student name: ").strip().title()

found = False

for s in students:
    if s["name"] == search_name:
        print("\nStudent Found:")
        print(s)
        found = True

if not found:
    print("Student not found")

age_str = "21"
age = int(age_str)
print("\nType Casting Example:", age, type(age))


# --------------------------------------------------
# PART 4: CONDITIONALS
# --------------------------------------------------

print("\nSTUDENT RESULTS")
print("----------------")

scores = []
pass_count = 0
fail_count = 0

for s in students:
    final_score = s["test"] + s["assignment"]
    scores.append(final_score)

    print("\nName:", s["name"])
    print("Score:", final_score)

    if final_score >= pass_mark:
        print("Status: PASS")
        pass_count += 1
    else:
        print("Status: FAIL")
        fail_count += 1

    if s["attendance"] < 75:
        print("Attendance: LOW")

    if final_score >= 30 and s["attendance"] >= 85:
        print("Performance: EXCELLENT")


# --------------------------------------------------
# PART 5: LOOPS
# --------------------------------------------------

print("\nALL STUDENTS")
for s in students:
    print(s["name"])

print("\nWHILE LOOP DEMO")
i = 0
while i < len(students):
    print(students[i]["name"])
    i += 1


# --------------------------------------------------
# PART 6: FUNCTIONS
# --------------------------------------------------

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


def student_report(s):
    score = final_score(s["test"], s["assignment"])
    print("\nREPORT:", s["name"])
    print("Score:", score)
    print("Grade:", grade(score))
    print("Attendance:", attendance_check(s["attendance"]))


student_report(students[0])


# --------------------------------------------------
# PART 7: MODULES
# --------------------------------------------------

print("\nAVERAGE SCORE:", statistics.mean(scores))
print("RANDOM STUDENT:", random.choice(student_names))


# --------------------------------------------------
# PART 8: SUMMARY REPORT
# --------------------------------------------------

print("\nSUMMARY REPORT")
print("--------------")

print("Total Students:", len(students))
print("Average Score:", sum(scores) / len(scores))
print("Highest Score:", max(scores))
print("Lowest Score:", min(scores))
print("Passed:", pass_count)
print("Failed:", fail_count)


# --------------------------------------------------
# EXTRA CHALLENGE (OPTION 4 - RECOMMENDED)
# PERFORMANCE REMARKS
# --------------------------------------------------

print("\nSTUDENT REMARKS")

for s in students:
    score = s["test"] + s["assignment"]

    if score >= 30:
        remark = "Excellent"
    elif score >= 25:
        remark = "Good"
    else:
        remark = "Needs Improvement"

    print(s["name"], "-", score, "-", remark)