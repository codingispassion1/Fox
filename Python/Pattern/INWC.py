"""
1 
2 2 
2 2 
3 3 3 
3 3 3 
3 3 3 
4 4 4 4 
4 4 4 4 
4 4 4 4 
4 4 4 4 
5 5 5 5 5 
5 5 5 5 5 
5 5 5 5 5 
5 5 5 5 5 
5 5 5 5 5 

"""

n = int(input("enter a number : "))

for i in range(n+1):
    for j in range(i):
        for k in range(i):
            print(i,end="  ")
        print()