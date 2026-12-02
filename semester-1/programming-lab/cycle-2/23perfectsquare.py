s = int(input("Enter the starting range:"))
e = int(input("Enter the ending range:"))
for i in range(s, e + 1):
    if (1000 <= i <= 9999):
        if (int(i**0.5)**2 == i):
            digits = str(i)
            if (all(int(d) % 2 == 0 for d in digits)):
                print(i)