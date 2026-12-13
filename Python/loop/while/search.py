# Search for a number x in this list using a loop:

num = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

n = int(input("Enter the num : "))

i = 0
found = False
while i < len(num):
    if n == num[i]:
        print("found", num[i], "at index", i)
        found = True
        break
    i += 1

if not found:
    print("not found")

