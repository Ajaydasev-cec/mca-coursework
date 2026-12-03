# 20MCA131 - Programming Lab (Python)

Laboratory programs covering Python fundamentals, control structures, functions, modules and packages, object-oriented programming, and file handling.

## Cycle 1: Python Basics, Operators, and Collection Data Types

1. **Future Leap Years**
   - **Aim:** Display all future leap years from the current year up to a final year entered by the user.

2. **List Comprehensions**
   - **Aim:** Use list comprehensions to:
     - (a) Generate a list of positive numbers from a given list of integers.
     - (b) Generate the squares of N numbers.
     - (c) Form a list of vowels selected from a given word.
     - (d) List the ordinal value of each element in a word using `ord()`.

3. **Word Occurrence Counter**
   - **Aim:** Count the occurrences of each word in a given line of text.

4. **Filter Numbers Greater Than 100**
   - **Aim:** Prompt the user for a list of integers and store `'over'` in place of all values greater than 100.

5. **Character Frequency in Names**
   - **Aim:** Store a list of first names and count the total occurrences of the letter `'a'` within the list.

6. **List Comparison Operations**
   - **Aim:** Input two lists of integers and check:
     - (a) Whether the lists are of the same length.
     - (b) Whether the lists sum to the same value.
     - (c) Whether any value occurs in both lists.

7. **Replace Repeated First Character**
   - **Aim:** Generate a new string from an input string where all occurrences of the first character are replaced with `'$'`, except the first character itself (e.g., `onion` -> `oni$n`).

8. **Swap First and Last Characters**
   - **Aim:** Create a new string from a given string where the first and last characters are exchanged (e.g., `python` -> `nythop`).

9. **Area of a Circle**
   - **Aim:** Accept the radius from the user and calculate the area of a circle.

10. **Biggest of Three Numbers**
    - **Aim:** Find the largest among three numbers entered by the user.

11. **Extract File Extension**
    - **Aim:** Accept a filename from the user and print its file extension.

12. **First and Last Colors**
    - **Aim:** Create a list of colors from comma-separated color names entered by the user and display the first and last colors.

13. **Compute n + nn + nnn**
    - **Aim:** Accept an integer `n` and compute the value of `n + nn + nnn`.

14. **Color List Difference**
    - **Aim:** Print all colors from `color-list1` that are not contained in `color-list2`.

15. **Merge Strings with Character Swap**
    - **Aim:** Create a single space-separated string from two input strings by swapping the characters at index position 1.

16. **Sort a Dictionary**
    - **Aim:** Sort a dictionary in both ascending and descending order.

17. **Merge Two Dictionaries**
    - **Aim:** Merge two dictionaries into a single dictionary.

18. **GCD of Two Numbers**
    - **Aim:** Find the Greatest Common Divisor (GCD) of two numbers.

19. **Remove Even Numbers from a List**
    - **Aim:** Create a new list by removing all even numbers from a given list of integers.

## Cycle 2: Control Structures, Functions, and Strings

1. **Sum of List Items**
   - **Aim:** Find the sum of all items in a list.

2. **Factorial of a Number**
   - **Aim:** Find the factorial of a given number.

3. **Fibonacci Series**
   - **Aim:** Generate the Fibonacci series of N terms.

4. **Four-Digit Even-Digit Perfect Squares**
   - **Aim:** Generate a list of four-digit numbers in a given range where all digits are even and the number is a perfect square.

5. **Number Pyramid Pattern**
   - **Aim:** Display a number pyramid with the step number accepted from the user (e.g., for N = 4: `1`, `2 4`, `3 6 9`, `4 8 12 16`).

6. **Character Frequency in a String**
   - **Aim:** Count the number of occurrences of each character (character frequency) in a given string.

7. **Append `'ing'` or `'ly'`**
   - **Aim:** Add `'ing'` at the end of a given string; if it already ends with `'ing'`, add `'ly'` instead.

8. **Length of Longest Word**
   - **Aim:** Accept a list of words and return the length of the longest word.

9. **Star Pattern with Nested Loops**
   - **Aim:** Construct a star pattern using nested loops.

10. **Factors of a Number**
    - **Aim:** Generate all factors of a given number.

11. **Area Using Lambda Functions**
    - **Aim:** Write lambda functions to find the area of a square, rectangle, and triangle.

## Cycle 3: Modules and Packages

1. **Built-in Packages**
   - **Aim:** Work with built-in packages in Python.

2. **Custom Package & Sub-package (`graphics`)**
   - **Aim:** Create a package named `graphics` containing modules `rectangle` and `circle`, and a sub-package `3D-graphics` containing modules `cuboid` and `sphere`. Include methods to compute the area and perimeter (or surface area/volume as applicable) of the respective figures in each module, and write programs to calculate them using different import statements (including selective module imports and `import *` statements).

## Cycle 4: Object-Oriented Programming and Exception Handling

1. **Rectangle Class & Area Comparison**
   - **Aim:** Create a `Rectangle` class with `length` and `breadth` attributes and methods to find its area and perimeter, then compare two `Rectangle` objects by their area.

2. **Bank Account Class**
   - **Aim:** Create a `Bank` account class with members for account number, name, account type, and balance, including a constructor and methods to deposit and withdraw money.

3. **Operator Overloading (`<`) for Rectangle Area**
   - **Aim:** Create a `Rectangle` class with private attributes `length` and `width`, and overload the `<` operator to compare the area of two rectangles.

4. **Operator Overloading (`+`) for Time**
   - **Aim:** Create a `Time` class with private attributes `hour`, `minute`, and `second`, and overload the `+` operator to find the sum of two time objects.

5. **Multilevel Inheritance & Method Overriding (Book Hierarchy)**
   - **Aim:** Create a `Publisher` class (`name`), derive a `Book` class (`title`, `author`), and derive a `Python` class (`price`, `no_of_pages`) to display information about a Python book using base class constructor invocation and method overriding.

## Cycle 5: File Handling and Regular Expressions

1. **Read File Line by Line into a List**
   - **Aim:** Write a Python program to read a file line by line and store it into a list.

2. **Copy Odd Lines Between Files**
   - **Aim:** Write a Python program to copy odd lines of one file to another file.

3. **Read CSV Rows as Lists of Strings**
   - **Aim:** Write a Python program to read each row from a given CSV file and print a list of strings.

4. **Read Specific CSV Columns**
   - **Aim:** Write a Python program to read specific columns of a given CSV file and print the content of the columns.

5. **Write and Read Dictionary with CSV**
   - **Aim:** Write a Python program to write a Python dictionary to a CSV file, then read the CSV file back and display its content.

