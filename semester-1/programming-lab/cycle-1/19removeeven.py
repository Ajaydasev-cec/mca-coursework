numbers = input("Enter integers:").split()
result = []
for n in numbers:
    n = int(n)
    if n % 2 != 0:
        result.append(n)
print("List:", result)