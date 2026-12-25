# Exercise 2. Get the Middle Three Characters
# Practice Problem: Write a program to create a new string made of the middle three characters of an input string of odd length.

# Exercise Purpose: Practice string slicing with calculated start and stop positions, so you can extract exactly the part of a text you need.
 
# Given Input: str1 = "JhonDipPeta"
 
# Expected Output: Dip

name = input("Enter Your Name: ")
middle = int(len(name)/2)
print(middle)
print(name[middle-1 : middle+2])