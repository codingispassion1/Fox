a = int(input("Enter A : "))
b = int(input("Enter B : "))
c = int(input("Enter C : "))

if a > b:
    if a > c:
        print("A is greatest")
elif b > c:
    if b > a:
        print("B is greatest")
else:
    print("C is greatest")            
