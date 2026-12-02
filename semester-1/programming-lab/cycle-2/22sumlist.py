numbers = input("Enter numbers:").split()
total = 0
for n in numbers:
    total = total + int(n)
print("Sum:", total)