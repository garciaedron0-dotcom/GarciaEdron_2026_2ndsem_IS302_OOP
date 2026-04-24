class Person_EBG:
    def __init__(self_EBG, name_EBG, age_EBG):
        self_EBG.name_EBG = name_EBG
        self_EBG.age_EBG = age_EBG

class Student_EBG(Person_EBG):
    def __init__(self_EBG, name_EBG, age_EBG, course_EBG):
        super().__init__(name_EBG, age_EBG)
        self_EBG.course_EBG = course_EBG

    def display_student_EBG(self_EBG):
        print("Name:", self_EBG.name_EBG)
        print("Age:", self_EBG.age_EBG)
        print("Course:", self_EBG.course_EBG)

student1_EBG = Student_EBG("Maria", 20, "BSIS")
student1_EBG.display_student_EBG()
