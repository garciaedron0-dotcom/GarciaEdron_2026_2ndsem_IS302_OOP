class Person_EBG:
    def __init__(self_EBG, name_EBG, age_EBG):
        self_EBG.__name_EBG = name_EBG
        self_EBG.__age_EBG = age_EBG

    def get_name_EBG(self_EBG):
        return self_EBG.__name_EBG

    def get_age_EBG(self_EBG):
        return self_EBG.__age_EBG

p1_EBG = Person_EBG("Maria", 20)
print("Name:", p1_EBG.get_name_EBG())
print("Age:", p1_EBG.get_age_EBG())
