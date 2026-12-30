# Exercise 19. Check for an Armstrong Number
# Practice Problem: Write a program to check if a number is an Armstrong number. An Armstrong number (for a 3-digit number) is an integer such that the sum of the cubes of its digits is equal to the number itself (e.g., 153 = 1^3 + 5^3 + 3^3).

# Help: Check Armstrong Number in Python
 
# Exercise Purpose: Practice moving between str() and int() while applying ** to each digit, a useful skill for number checks and validation.
 
# Given Input: num = 153
 
# Expected Output:
 
# 153 is an Armstrong number

num = 153
arm_num = 0
original_num = num

while num > 0:
    update_num = num % 10
    update_num = (update_num ** 3)
    arm_num = update_num + arm_num
    num = num // 10
if original_num == arm_num:
    print(f"{original_num} is an Armstrong number.")
else:
    print(f"{original_num} is not an Armstrong number.")
