# Exercise 17. Find Factorial of a Number
# Practice Problem: Write a program to use a loop to find the factorial of a given number (e.g., 5!). The factorial of N is the product of all integers from 1 to N.

# Help: Python Programs to Find Factorial of a Number
 
# Exercise Purpose: Practice repeated multiplication in a loop while handling zero and negative input with if-elif-else, so your function gives sensible results for every number.
 
# Given Input: num = 5
 
# Expected Output:
 
# The factorial of 5 is 120


number = int(input("Enter a Number: "))
fact = 1
for i in range(1, number+1):
    fact = i * (fact)
print(f"The factorial of {number} is {fact}")