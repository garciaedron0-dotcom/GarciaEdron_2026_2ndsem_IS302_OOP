class Animal_EBG:
    def speak_EBG(self_EBG):
        print("Animal makes a sound")

class Dog_EBG(Animal_EBG):
    def speak_EBG(self_EBG):
        print("Dog barks")

class Cat_EBG(Animal_EBG):
    def speak_EBG(self_EBG):
        print("Cat meows")

animals_EBG = [Dog_EBG(), Cat_EBG()]
for animal_EBG in animals_EBG:
    animal_EBG.speak_EBG()
