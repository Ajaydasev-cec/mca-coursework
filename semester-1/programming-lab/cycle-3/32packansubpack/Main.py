import graphics.rectangle
print("Area of Rectangle:", graphics.rectangle.area(10, 5))
print("Perimeter of Rectangle:", graphics.rectangle.perimeter(10, 5))
from graphics import circle
print("Circle Area:", circle.area(7))
print("Circle Perimeter:", circle.perimeter(7))
from graphics.rectangle import *
print("Area:", area(10, 5))
print("Perimeter:", perimeter(10, 5))
from graphics.graphics_3D import cuboid, sphere
print("Cuboid Area:", cuboid.area(4, 3, 2))
print("Cuboid Perimeter:", cuboid.perimeter(4, 3, 2))
from graphics.graphics_3D.cuboid import *
print("Cuboid Area:", area(4, 3, 2))
print("Cuboid Perimeter:", perimeter(4, 3, 2))
print("Sphere Area:", sphere.area(4, 3, 2))
print("Sphere Perimeter:", sphere.perimeter(7))