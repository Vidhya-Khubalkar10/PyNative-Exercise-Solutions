# Exercise 8. Count Occurrences of an Element
# Practice Problem: Given a list of numbers, use a loop to count how many times a specific number (e.g., 10) appears.
 
# Help: Python List Methods
 
# Exercise Purpose: Practice updating a counter with an if check inside a loop, so you understand what the built-in count() method does for you.

# Given Input:

# list1 = [10, 20, 10, 30, 10, 40, 50]
# target = 10


list1 = [10, 20, 10, 30, 10, 40, 50]
target = 10
count = 0
for i in list1:
    if i == 10:
        count += 1
print(count)