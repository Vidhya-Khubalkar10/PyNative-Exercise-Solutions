# Exercise 20. Print Right-Angled Triangle Number Pattern
# Practice Problem: Write a program to print a right-angled triangle pattern where each row contains increasing numbers up to the row number.

# Exercise Purpose: Learn how an outer loop controls the length of an inner loop through range(), the basis for grids, tables, and patterns.
 
# Given Input: None (Pattern height is 5).
 
# Expected Output:
 
# 1 
# 1 2 
# 1 2 3 
# 1 2 3 4 
# 1 2 3 4 5


for i in range(1,6):
    for j in range(1, i+1):
        print(j, end=" ")
    print()



# 1
# 2 2
# 3 3 3
# 4 4 4 4
# 5 5 5 5 5

for i in range(1, 6):
    for j in range(1, i+1):
        print(i, end=" ")
    print()