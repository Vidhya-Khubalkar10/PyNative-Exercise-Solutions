# Exercise 21. Print a Decreasing Number Pattern
# Practice Problem: Write a program to use for loop to print the following reverse number pattern:
 
# 5 4 3 2 1 
# 4 3 2 1 
# 3 2 1 
# 2 1 
# 1
# Exercise Purpose: Practice nested loops with a negative range() step, so you can control where each row starts and when it ends.
 
# Given Input: n = 5
 
# Expected Output: (As shown in the problem description)
n = 5

for i in range(n, 0):
    for j in range(i):
        print(i, end= " ")
    print()
