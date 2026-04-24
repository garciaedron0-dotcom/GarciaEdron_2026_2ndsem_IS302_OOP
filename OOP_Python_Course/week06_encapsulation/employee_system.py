class Employee_EBG:
    def __init__(self_EBG, name_EBG):
        self_EBG.__name_EBG = name_EBG
        self_EBG.__salary_EBG = 0

    def set_salary_EBG(self_EBG, salary_EBG):
        if salary_EBG > 0:
            self_EBG.__salary_EBG = salary_EBG

    def get_salary_EBG(self_EBG):
        return self_EBG.__salary_EBG

emp_EBG = Employee_EBG("Ana")
emp_EBG.set_salary_EBG(30000)
print("Salary:", emp_EBG.get_salary_EBG())
