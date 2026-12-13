import pandas as pd

data = {
    "Name" : ["Anushree","Krishna", "Navya", "Lehya", "khan"],
    "Age" : [22, 25, 30, None, 40],
    "city" : ["Kolkata", "Bangalore", "Hyderabad", "Chennai", None],
    "salary" : [1000000, 50000, 60000, 55000, None]
}

df = pd.DataFrame(data)
print("original DataFrame")
print(df)

print(df.isnull().mean() * 100)

print(df.isnull().sum())
drop_df =df.dropna()

df["Age"].fillna(df["Age"].mean(), inplace=True)

print(df)