import math
import random
import datetime
import os

n = int(input("Enter a number:"))
print("Square root:", math.sqrt(n))
print("Factorial:", math.factorial(n))
print("Power:", math.pow(n, 2))
print("Value of pi:", math.pi)
print("Random number:", random.randint(1, 1000))

now = datetime.datetime.now()
print("Current date:", now.date())

print("Current directory:", os.getcwd())