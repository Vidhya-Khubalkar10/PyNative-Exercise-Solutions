# Exercise 16. Check for a Palindrome Number
# Practice Problem: Write a program to check if a given number is a palindrome. A palindrome number is a number that remains the same when its digits are reversed (e.g., 121, 343).

# Help: Python Programs to Check Palindrome Number
 
# Exercise Purpose: Practice saving the original value before a loop changes it, so you can reverse a number and still compare the result correctly.
 
# Given Input: number = 121
 
# Expected Output:
 
# Yes. Given number is palindrome number


number = int(input("Enter a Number: "))
orgiginal_num = number
rev = 0 
while number > 0:
    rev = (rev*10) + number % 10
    number = number // 10
if orgiginal_num == rev:
    print("Given number is palindrome number.")
else:
    print("Given number is not palindrome number")