from abc import ABC, abstractmethod


class Shape:
    @ abstractmethod
    def area():
        pass

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius ** 2

class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side ** 2

class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height

class Pizza(Circle):
    def __init__(self, radius, toppings):
        super().__init__(radius)
        self.toppings = toppings

    def area(self):
        return super().area() + len(self.toppings) * 2  

shape = [Circle(4) , Square(5) , Triangle(6, 7) , Pizza(8, ["pepperoni", "mushrooms"])]

for s in shape:
    print(f"{s.area()}cm²")