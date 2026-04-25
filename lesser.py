from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        value = self.side * self.side
        print("area computed")
        return value

s1 = Square(3)
s2 = Square(5)

result1 = s1.area()
result2 = s2.area()

areas = [result1, result2]
print(areas)