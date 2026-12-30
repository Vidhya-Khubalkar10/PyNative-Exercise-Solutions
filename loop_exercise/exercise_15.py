# Exercise 15. Find Largest and Smallest Digit
# Practice Problem: Write a program to find the largest and smallest digit within a given integer (e.g., in 75869, the largest is 9 and the smallest is 5).

# Help: Count Digits of a Number in Python
 
# Exercise Purpose: Practice tracking the best value found so far while a while loop extracts digits, a pattern that finds extremes in any data.
 
# Given Input: num = 75869
 
# Expected Output:
 
# Largest digit: 9
# Smallest digit: 5


number = 75869

counter = 0
min_extreme = 9
max_extreme = 0

while number > 0:
    is_extremes = number % 10
    if is_extremes > max_extreme:
        max_extreme = is_extremes
    if is_extremes < min_extreme:
        min_extreme = is_extremes
    number = number // 10
print(f"Largest digit: {max_extreme}")
print(f"Smallest digit: {min_extreme}")