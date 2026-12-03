numbers = input("Enter numbers:").split()
print("Original list:", numbers)
for i in range(len(numbers)):
    numbers[i] = int(numbers[i])
for i in range(len(numbers)):
    if numbers[i] > 100:
        numbers[i] = "over"
print("New list:", numbers)
