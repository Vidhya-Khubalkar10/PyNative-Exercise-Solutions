# Exercise 3. Insert String in the Middle
# Practice Problem: Given two strings, s1 and s2, create a new string by appending s2 in the middle of s1.

# Exercise Purpose: Learn to split a string with slices and rebuild it with +, so you can insert text even though strings are immutable.
 
# Given Input: s1 = "Ault" s2 = "Kelly"
#  
# Expected Output: AuKellylt

def ins_string():
    str1 = input("S1: ")
    str2 = input("S2: ")
    middle = int(len(str1)/2)

    print(str1[:middle] + str2 + str1[middle-1:])


ins_string()