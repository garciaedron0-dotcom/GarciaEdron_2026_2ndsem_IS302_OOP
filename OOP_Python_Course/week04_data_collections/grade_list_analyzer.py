grades_EBG = []
for i in range(1, 6):
    grade = float(input(f"Enter grade {i}: "))
    grades_EBG.append(grade)

average = sum(grades_EBG) / len(grades_EBG)
highest = max(grades_EBG)
lowest = min(grades_EBG)

print(f"Average Grade: {average:.1f}")
print(f"Highest Grade: {highest}")
print(f"Lowest Grade: {lowest}")
