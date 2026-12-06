# Task 1: Student Grading and Performance Analysis
marks = []
while len(marks) < 10:
    try:
        m = float(input(f"Enter mark for student {len(marks) + 1} (0-100): "))
    except ValueError:
        print("Invalid input. Enter a number.")
        continue
    if m < 0 or m > 100:
        print("Mark must be between 0 and 100.")
        continue
    marks.append(m)

passed = failed = 0
for i, m in enumerate(marks, 1):
    if m >= 90:
        grade = "A"
    elif m >= 80:
        grade = "B"
    elif m >= 70:
        grade = "C"
    elif m >= 60:
        grade = "D"
    else:
        grade = "F"
    if m >= 50:
        passed += 1
    else:
        failed += 1
    print(f"Student {i}: {m} -> Grade {grade}")

print(f"Passed: {passed}")
print(f"Failed: {failed}")
print(f"Highest mark: {max(marks)}")
print(f"Class average: {sum(marks) / len(marks):.2f}")
