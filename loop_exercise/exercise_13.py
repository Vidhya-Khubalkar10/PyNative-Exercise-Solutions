# Exercise 13. Count Digits in a Number
# Practice Problem: Write a program to count the total number of digits in a given integer using a while loop.

# Exercise Purpose: Learn to shrink a number with floor division // in a while loop, so you can work with digits without converting to a string.
 
# Given Input: 75869

# Expected Output: Total digits are: 5


number = 75869
counter = 0

while number > 0:
    number = number // 10
    counter += 1
print(counter)