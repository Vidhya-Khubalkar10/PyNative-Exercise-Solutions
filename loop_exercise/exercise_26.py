# Exercise 26. Print Full Multiplication Table (1–10)
# Practice Problem: Write a program to print the full multiplication table from 1 to 10 in a grid format.
 
# Exercise Purpose: Practice printing rows and columns with nested loops and end=, so you can display tabular data in neat, aligned form.
 
# Given Input: None (Range 1-10)
 
# Expected Output:
 
# 1	2	3	4	5	6	7	8	9	10	
# 2	4	6	8	10	12	14	16	18	20	
# ...
# 10	20	30	40	50	60	70	80	90	100


number = int(input("Enter a number: "))

for i in range(1, number+1):
    for j in range(1,11):
        print(i*j, end=" ")
    print()