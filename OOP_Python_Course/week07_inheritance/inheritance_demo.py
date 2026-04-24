class Animal_EBG:
    def __init__(self_EBG, name_EBG):
        self_EBG.name_EBG = name_EBG

    def speak(self_EBG):
        print(self_EBG.name_EBG, "makes a sound")

class Dog_EBG(Animal_EBG):
    def bark(self_EBG):
        print(self_EBG.name_EBG, "barks")

dog1_EBG = Dog_EBG("Buddy")
dog1_EBG.speak()
dog1_EBG.bark()
