from abc import ABC, abstractmethod


class Polygon(ABC):
    @abstractmethod
    def area(self):
        pass

class Rectangle(Polygon):
    def __init__(self, l, w):
        self.l = l
        self.w = w

    def area(self):
        return self.l * self.w


class Triangle(Polygon):
    def __init__(self, b, h):
        self.b = b
        self.h = h

    def area(self):
        return 0.5 * self.b * self.h


class Square(Rectangle):
    def __init__(self, s):
        super().__init__(s, s)


shapes = [
    Rectangle(4, 5),
    Triangle(3, 6),
    Square(4)
]

for shape in shapes:
    print(f"{shape.__class__.__name__} Area: {shape.area()}")