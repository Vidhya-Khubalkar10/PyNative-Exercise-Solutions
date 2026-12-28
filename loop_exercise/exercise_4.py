# Exercise 4. Sum Numbers from 1 to N
# Practice Problem: Write a program that accepts a number from the user and calculates the sum of all numbers from 1 up to that number.
 
# Exercise Purpose: Practice adding values to a running total with += inside a loop, a pattern you can reuse for scores, prices, and averages.
 
# Given Input: Enter number: 10
 
# Expected Output: Sum is: 55

number = int(input("Enter a number: "))
n = 0
for i in range(1, number+1):
    n = n + i
print(n)