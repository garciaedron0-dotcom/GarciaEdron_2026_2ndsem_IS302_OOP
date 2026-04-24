name_EBG = input("Enter student name: ")
course_EBG = input("Enter course: ")
with open("students.txt", "a") as file_EBG:
    file_EBG.write(name_EBG + "," + course_EBG + "\n")

print("\nStudent Records")
with open("students.txt", "r") as file_EBG:
    for line_EBG in file_EBG:
        print(line_EBG.strip())
