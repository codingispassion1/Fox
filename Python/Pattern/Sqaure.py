# print a square pattern of given size


n = int(input("Enter the Size of Squaree : "))

for i in range(n):
    for j in range(n):
        print("*", end=" ")
    print()