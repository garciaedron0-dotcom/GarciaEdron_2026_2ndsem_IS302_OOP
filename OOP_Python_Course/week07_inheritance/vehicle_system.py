class Vehicle_EBG:
    def __init__(self_EBG, brand_EBG, model_EBG):
        self_EBG.brand_EBG = brand_EBG
        self_EBG.model_EBG = model_EBG

class Car_EBG(Vehicle_EBG):
    def __init__(self_EBG, brand_EBG, model_EBG, year_EBG):
        super().__init__(brand_EBG, model_EBG)
        self_EBG.year_EBG = year_EBG

    def display_car_EBG(self_EBG):
        print(self_EBG.brand_EBG, self_EBG.model_EBG, self_EBG.year_EBG)

car1_EBG = Car_EBG("Toyota", "Corolla", 2022)
car1_EBG.display_car_EBG()
