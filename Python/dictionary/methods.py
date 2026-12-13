info = {
    "Name" : "Aniruddh Sharma",
    "Subject" : ["CN","MC","PY","ML","DM","SE"],
    "age" : 22,
    "is_adult" : True,
    "CGPA" : 9.65
    }

print(info.keys())
print(info.values())
print(info.items())
print(info.get("age"))
info.update({"city" : "Samastipur"})