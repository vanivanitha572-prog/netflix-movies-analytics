import pandas as pd

df = pd.read_csv("data/netflix.csv")

df.drop_duplicates(inplace=True)

df.fillna("Unknown", inplace=True)

print("Data Cleaned Successfully")