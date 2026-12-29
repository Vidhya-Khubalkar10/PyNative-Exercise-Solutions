# Exercise 11. Reverse a String (No Slicing)
# Practice Problem: Write a program that takes a string and reverses it using a for loop. While Python’s [::-1] shortcut is famous, reversing a string manually is a classic way to understand how sequences are constructed.
 
# Help: Strings in Python
 
# Exercise Purpose: Practice building a new string one character at a time in a for loop, which shows how to work with immutable text.
 
# Given Input: "Python"

original_string = "Python"
rev_string = ""

for i in original_string:
    rev_string = i + rev_string
print(rev_string)