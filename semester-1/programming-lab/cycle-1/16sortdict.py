d = {}
n = int(input("Enter number of elements:"))
for i in range(n):
    key = input("Enter key:")
    value = int(input("Enter value:"))
    d[key] = value

print("Ascending:", sorted(d.values()))
print("Descending:", sorted(d.values(), reverse=True))