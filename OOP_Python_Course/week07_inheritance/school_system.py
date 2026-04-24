class Person_EBG:
    def __init__(self_EBG, name_EBG, age_EBG):
        self_EBG.name_EBG = name_EBG
        self_EBG.age_EBG = age_EBG

    def display_info_EBG(self_EBG):
        print("Name:", self_EBG.name_EBG)
        print("Age:", self_EBG.age_EBG)

class Student_EBG(Person_EBG):
    def __init__(self_EBG, name_EBG, age_EBG, course_EBG):
        super().__init__(name_EBG, age_EBG)
        self_EBG.course_EBG = course_EBG

    def display_info_EBG(self_EBG):
        super().display_info_EBG()
        print("Course:", self_EBG.course_EBG)

class Teacher_EBG(Person_EBG):
    def __init__(self_EBG, name_EBG, age_EBG, subject_EBG):
        super().__init__(name_EBG, age_EBG)
        self_EBG.subject_EBG = subject_EBG

    def display_info_EBG(self_EBG):
        super().display_info_EBG()
        print("Subject:", self_EBG.subject_EBG)

# Example usage
student_EBG = Student_EBG("Maria", 20, "BSIS")
teacher_EBG = Teacher_EBG("Mr. Smith", 45, "Mathematics")

print("Student Info:")
student_EBG.display_info_EBG()
print("\nTeacher Info:")
teacher_EBG.display_info_EBG()
