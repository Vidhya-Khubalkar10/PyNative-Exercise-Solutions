# Exercise 14. Reverse an Integer
# Practice Problem: Write a program to reverse a given integer number (e.g., 76542 should become 24567).

# Exercise Purpose: Practice extracting digits with % and rebuilding a number with arithmetic, a method that also works in languages without easy string slicing.
 
# Given Input: 76542
 
# Expected Output: 24567

number = 1200
reversed_num = 0

while number > 0:
    counter = (number % 10)
    number = number // 10
    reversed_num =  (reversed_num * 10) + counter 
print(reversed_num)
