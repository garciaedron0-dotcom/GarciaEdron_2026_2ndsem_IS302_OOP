import math

class Shape_EBG:
    def area_EBG(self_EBG):
        pass  # Placeholder for polymorphism

class Rectangle_EBG(Shape_EBG):
    def __init__(self_EBG, width_EBG, height_EBG):
        self_EBG.width_EBG = width_EBG
        self_EBG.height_EBG = height_EBG

    def area_EBG(self_EBG):
        return self_EBG.width_EBG * self_EBG.height_EBG

class Circle_EBG(Shape_EBG):
    def __init__(self_EBG, radius_EBG):
        self_EBG.radius_EBG = radius_EBG

    def area_EBG(self_EBG):
        return math.pi * self_EBG.radius_EBG ** 2

class Triangle_EBG(Shape_EBG):
    def __init__(self_EBG, base_EBG, height_EBG):
        self_EBG.base_EBG = base_EBG
        self_EBG.height_EBG = height_EBG

    def area_EBG(self_EBG):
        return 0.5 * self_EBG.base_EBG * self_EBG.height_EBG

# Example usage
rectangle_EBG = Rectangle_EBG(10, 5)
circle_EBG = Circle_EBG(5)
triangle_EBG = Triangle_EBG(8, 6)

print(f"Rectangle Area: {rectangle_EBG.area_EBG()}")
print(f"Circle Area: {circle_EBG.area_EBG():.1f}")
print(f"Triangle Area: {triangle_EBG.area_EBG()}")
