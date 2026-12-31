# Exercise 27. Calculate Cumulative List Sum
# Practice Problem: Given a list of numbers, create a new list where each element is the sum of all elements from the original list up to that position.

# Exercise Purpose: Practice keeping a running total and storing each step with append(), a technique used for account balances and growth charts.
 
# Given Input: [1, 2, 3, 4]
 
# Expected Output: 
# Cumulative Sum: [1, 3, 6, 10]


numbers = [1, 2, 3, 4]

cumu_list = []
run_total = 0

for number in numbers:
    run_total = run_total + number
    cumu_list.append(run_total)
print(cumu_list)