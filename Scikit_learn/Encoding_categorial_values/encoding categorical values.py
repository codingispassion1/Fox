from sklearn.preprocessing import LabelEncoder

le = LabelEncoder()

data = ["Apple", "Banana", "Orange", "Apple"]

encoded = le.fit_transform(data)

print(encoded)