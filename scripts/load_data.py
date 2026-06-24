import pandas as pd
import sqlite3

df = pd.read_csv("data/netflix.csv")

conn = sqlite3.connect("database/netflix.db")

df.to_sql(
    "Movies",
    conn,
    if_exists="replace",
    index=False
)

conn.close()

print("Data Loaded Successfully")