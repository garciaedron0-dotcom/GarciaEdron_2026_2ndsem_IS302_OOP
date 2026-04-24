student_name = input("Enter student name: ")

grades_EBG = []
for i in range(1, 4):
    grade_EBG = float(input(f"Enter grade for subject {i}: "))
    grades_EBG.append(grade_EBG)

average = sum(grades_EBG) / len(grades_EBG)

if average >= 90:
    remark = "Excellent"
elif average >= 85:
    remark = "Very Good"
elif average >= 80:
    remark = "Good"
elif average >= 75:
    remark = "Fair"
else:
    remark = "Failed"

print(f"\nStudent Name: {student_name}")
print(f"Average Grade: {average:.2f}")
print(f"Remark: {remark}")
