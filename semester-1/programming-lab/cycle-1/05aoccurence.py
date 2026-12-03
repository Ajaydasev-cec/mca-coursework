names = []
n = int(input("How many names:"))
for i in range(n):
    name = input("Enter name:")
    names.append(name)
print(names)
count = 0
for name in names:
    count += name.lower().count('a')
print("Total a:", count)
