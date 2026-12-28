# Exercise 3. Print “Done” After a Loop
# Practice Problem: Write a program to display a message “Done” after the successful execution of a for loop that iterates from 0 to 4.

# Exercise Purpose: Learn to attach an else block to a for loop, so you can run code only when the loop finishes without a break.
 
# Given Input: None


for i in range(0, 5):
    print(i)
else:
    print("Done!")



# Alternative using if in loop
for i in range(0, 5):
    print(i)
    if i == 4:
        print("Done!")