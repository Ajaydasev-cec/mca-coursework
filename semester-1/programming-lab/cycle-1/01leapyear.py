import datetime

year_1 = datetime.datetime.now().year
year_2 = int(input("Enter a year:"))

if year_1 > year_2:
    start = year_2
    end = year_1
else:
    start = year_1
    end = year_2
print("Leap years:")

for year in range(start, end + 1):
    if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
        print(year)
