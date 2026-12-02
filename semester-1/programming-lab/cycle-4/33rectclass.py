class Rectangle:
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth
    def area(self):
        return self.length * self.breadth
    def perimeter(self):
        return 2 * (self.length + self.breadth)

r1 = Rectangle(10, 5)
r2 = Rectangle(8, 6)
print("Area of First Rectangle:", r1.area())
print("Perimeter of First Rectangle:", r1.perimeter())
print("Area of Second Rectangle:", r2.area())
print("Perimeter of Second Rectangle:", r2.perimeter())
if r1.area() > r2.area():
    print("First rectangle has more area")
elif r1.area() < r2.area():
    print("Second rectangle has less area")
else:
    print("Both rectangle have equal area")