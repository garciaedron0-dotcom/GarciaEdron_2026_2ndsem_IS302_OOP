class Employee_EBG:
    def work_EBG(self_EBG):
        print("Employee performs tasks")

class Programmer_EBG(Employee_EBG):
    def work_EBG(self_EBG):
        print("Programmer writes code")

class Designer_EBG(Employee_EBG):
    def work_EBG(self_EBG):
        print("Designer creates UI designs")

employees_EBG = [Programmer_EBG(), Designer_EBG()]
for emp_EBG in employees_EBG:
    emp_EBG.work_EBG()
