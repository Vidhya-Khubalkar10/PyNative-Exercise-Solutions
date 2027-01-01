# Exercise 28. Filter Dictionary by Value Threshold
# Practice Problem: Given a dictionary of student scores, create a new dictionary that only includes students who scored above a certain threshold (e.g., 75).

# Help: Dictionaries in Python
 
# Exercise Purpose: Learn to loop over keys and values together with items(), so you can build a smaller dictionary from entries that match a rule.
 
# Given Input:
 
# scores = {"Alice": 85, "Bob": 70, "Charlie": 95, "David": 60} threshold = 75
# Expected Output:
 
# Passing Students: {'Alice': 85, 'Charlie': 95}

scores = {"Alice": 85, "Bob": 70, "Charlie": 95, "David": 60} 
threshold = 75

above_avg = {}

for name, score in scores.items():
    if score > threshold:
        above_avg[name] = score
print(above_avg)