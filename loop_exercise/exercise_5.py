# Exercise 5. Print a Number’s Multiplication Table
# Practice Problem: Create a program that takes an integer and prints its multiplication table from 1 to 10.

# Exercise Purpose: Practice using the loop variable from range() in a calculation, so you can produce a full sequence of results from one formula.
 
# Given Input: 2

number = int(input("Enter a number: "))

for i in range(1, 11):
    print(i*number)