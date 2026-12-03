list1 = list(map(int, input("Enter first list:").split()))
list2 = list(map(int, input("Enter the second list:").split()))

if len(list1) == len(list2):
    print("Both lists have the same length")
else:
    print("Lists are not of the same length")

if sum(list1) == sum(list2):
    print("Lists have the same sum")
else:
    print("Lists don't have the same sum")
common = set(list1) & set(list2)
if set(list1) & set(list2):
    print("Common values:", common)
else:
    print("No common values")
