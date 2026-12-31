# Exercise 22. Print Alternate Numbers (1–20)
# Practice Problem: Write a program to print a pattern of alternate numbers from 1 to 20 (e.g., 1, 3, 5…).
 
# Exercise Purpose: Learn to skip values with the step argument of range(), which avoids an extra if check and keeps the loop short.
 
# Given Input: Range: 1 to 20
 
# Expected Output: 1 3 5 7 9 11 13 15 17 19

number = int(input("Enter a number: "))

for i in range(1, number+1, 2):
    print(i, end= " ")