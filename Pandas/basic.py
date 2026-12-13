import pandas as pd 

df = pd.read_csv("/Users/aniruddhsharma/Downloads/Works/data.csv")
# print(df.head())

print("rows and columns")
print(df.shape)   

print("column names")       
print(df.columns)

# missing values