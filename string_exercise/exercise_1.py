# Exercise 1. Get First, Middle, and Last Characters
# Practice Problem: Write a program to create a new string made of an input string’s first, middle, and last characters.

# Help: Strings in Python
 
# Exercise Purpose: Practice picking characters by index and finding the middle with len(), so you can reach any position in a string of unknown length.
 
# Given Input: str1 = "James"
 
# Expected Output: Jms


name = input("Enter Your Name: ")
a = int(len(name)/2)
str1 = name[0] + name[a] + name[-1]
print(str1)