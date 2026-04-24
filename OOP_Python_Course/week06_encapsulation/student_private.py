class Student_EBG:
    def __init__(self_EBG, name_EBG, student_id_EBG, gpa_EBG):
        self_EBG.__name_EBG = name_EBG
        self_EBG.__student_id_EBG = student_id_EBG
        self_EBG.__gpa_EBG = gpa_EBG

    def get_student_info_EBG(self_EBG):
        print("Name:", self_EBG.__name_EBG)
        print("Student ID:", self_EBG.__student_id_EBG)
        print("GPA:", self_EBG.__gpa_EBG)

student1_EBG = Student_EBG("Juan", "2023-001", 1.75)
student1_EBG.get_student_info_EBG()
