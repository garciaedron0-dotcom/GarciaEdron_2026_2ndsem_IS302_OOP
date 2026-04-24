class Student:
    def __init__(self, name, student_id, course):
        self.name_EBG = name
        self.student_id_EBG = student_id
        self.course_EBG = course

    def display_student(self):
        print("Name:", self.name_EBG)
        print("Student ID:", self.student_EBG)
        print("Course:", self.course_EBG)


student1 = Student("Maria", "2023-001", "BSIS")
student1.display_student()
