list1 = input("Enter the first color list:").split(" ")
list2 = input("Enter the second color list:").split(" ")
for color in list1:
    if color not in list2:
        print(color)