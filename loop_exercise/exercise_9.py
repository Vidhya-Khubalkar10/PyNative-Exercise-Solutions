# Exercise 9. Print Elements at Odd Indexes
# Practice Problem: Given a Python list, use a loop to print only the elements that are located at odd index positions (index 1, 3, 5, etc.).
 
# Exercise Purpose: Learn to visit selected positions with the step argument of range(), which lets you pick list items by index instead of value.
 
# Given Input: my_list = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

my_list = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

for i in range(1, len(my_list), 2):
    print(my_list[i])




# Alternative
for i in range(len(my_list)):
    if i % 2 != 0:
        print(my_list[i])