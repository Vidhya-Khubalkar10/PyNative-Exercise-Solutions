print(1234//10)


print(1234%10)

print("\n")

for i in range(1, 6):           # outer loop (5 times run -> 0, 1, 2, 3, 4)
    for j in range(1, i+1):       # inner loop (-//-)
        print(j, end= " ")
    print()


print("\n")


for i in range(3):
    for j in range(3):
        print(j)
    print()
