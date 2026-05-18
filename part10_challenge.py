name = input("Enter student name to search: ").strip().title()

found = False

for s in students:
    if s["name"] == name:
        print("\nStudent Found:")
        print("Name:", s["name"])
        print("Test:", s["test"])
        print("Assignment:", s["assignment"])
        print("Attendance:", s["attendance"])
        found = True
        break

if not found:
    print("Student not found")