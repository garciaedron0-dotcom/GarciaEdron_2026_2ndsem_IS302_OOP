class Employee_EBG:
    def __init__(self_EBG, name_EBG, salary_EBG):
        self_EBG.name_EBG = name_EBG
        self_EBG.salary_EBG = salary_EBG

class Manager_EBG(Employee_EBG):
    def __init__(self_EBG, name_EBG, salary_EBG, department_EBG):
        super().__init__(name_EBG, salary_EBG)
        self_EBG.department_EBG = department_EBG

    def display_manager_EBG(self_EBG):
        print("Name:", self_EBG.name_EBG)
        print("Salary:", self_EBG.salary_EBG)
        print("Department:", self_EBG.department_EBG)

manager1_EBG = Manager_EBG("John", 50000, "IT")
manager1_EBG.display_manager_EBG()
