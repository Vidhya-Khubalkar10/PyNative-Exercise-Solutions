# Exercise 12. Count Vowels and Consonants
# Practice Problem: Write a program that counts the total number of vowels and consonants in a given sentence, ignoring spaces and special characters.
 
# Exercise Purpose: Practice classifying characters with isalpha() and the in operator, so you can ignore spaces and symbols when analyzing text.
 
# Given Input: "Loops are Fun!"

string = input("Enter: ").lower().replace(" ", "")
vowel = ["a","e","i","o","u"]
count_vowel = 0
count_consonant = 0

for _ in string:
    if _.isalpha():
        if _ in vowel:
            count_vowel += 1
        if _ not in vowel:
            count_consonant += 1

print("Vowels =", count_vowel)
print("Consonants =", count_consonant) 