student1 = ["Aniruddh Sharma",2023-3053,9.56]
marks = [89,91,85,90,92,88,95]
#-------------------------------------------------

print(student1[2])
print(type(student1))
print(len(student1))
#----------------------------------------------------

print("____________________________________")
print("slicing")
print("Starting with element 0 and end on index 4 : ",marks[:4])
print("Staring with index 3 upto last element : ",marks[3:])
print("staring with index 2 and end on index 5 : ",marks[2:5])
print("skip the step : ",marks[::2])
#negative slicing
print(marks[-5:-1])






