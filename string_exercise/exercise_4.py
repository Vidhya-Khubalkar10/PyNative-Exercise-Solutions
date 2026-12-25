# Exercise 4. Combine Characters from Two Strings
# Practice Problem: Given two strings, s1 and s2, create a new string from the first, middle, and last characters of each input string.
 
# Exercise Purpose: Practice combining indexing with concatenation using +, so you can build codes or short labels from parts of several strings.
 
# Given Input: s1 = "America" s2 = "Japan"
 
# Expected Output: AJrpan

def first_middle():
    str1 = input("Enter str1: ")
    str2 = input("Enter str2: ")
    str1_f = str1[0]
    str1_m = int(len(str1)/2)
    str2_f = str2[0]
    str2_m = int(len(str2)/2)
    print(f"Merged String: {str1_f}{str2_f}{str1[str1_m:]}{str2[str2_m]}")

first_middle()