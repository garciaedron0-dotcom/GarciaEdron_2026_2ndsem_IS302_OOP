class Car:
    def __init__(self, brand, model, year):
        self.brand_EBG = brand
        self.model_EBG = model
        self.year_EBG = year

    def display_car(self):
        print(self.brand_EBG, self.model_EBG, self.year_EBG)


car1 = Car("Toyota", "Corolla", 2020)
car1.display_car()
