class Rectangle:
    def __init__(self, length, breadth):
        self.__length = length
        self.__breadth = breadth

    def area(self):
        return self.__length * self.__breadth

    def __lt__(self, other):
        return self.area() < other.area()

r1 = Rectangle(10, 2)
r2 = Rectangle(20, 2)
if r1 < r2:
    print("First rectangle has more area")
if r2 > r1:
    print("Second rectangle has more area")
else:
    print("Both rectangles have equal area")