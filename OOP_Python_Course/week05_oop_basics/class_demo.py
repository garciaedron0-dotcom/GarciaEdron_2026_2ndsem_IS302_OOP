class Person:
    def __init__(self, name, age):
        self.name_EBG = name
        self.age_EBG = age

    def display_info(self):
        print("Name:", self.name_EBG)
        print("Age:", self.age_EBG)


p1 = Person("Juan", 20)
p1.display_info()
