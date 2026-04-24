class Dog_EBG:
    def speak_EBG(self_EBG):
        print("Dog barks")

class Cat_EBG:
    def speak_EBG(self_EBG):
        print("Cat meows")

animals_EBG = [Dog_EBG(), Cat_EBG()]
for animal_EBG in animals_EBG:
    animal_EBG.speak_EBG()
