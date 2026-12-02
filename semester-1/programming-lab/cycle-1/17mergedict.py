d1 = {}
d2 = {}
n1 = int(input("Enter the number of elements in dictionary 1:"))
for i in range(n1):
    key = input("Enter key:")
    value = input("Enter value:")
    d1[key] = value

n2 = int(input("Enter the number of elements in dictionary 2:"))
for i in range(n2):
    key = input("Enter key:")
    value = input("Enter value:")
    d2[key] = value
d1.update(d2)
print("Merged dictionary:", d1)