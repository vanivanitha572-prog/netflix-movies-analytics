import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/netflix.csv")

movies = df.groupby("genre").size()

movies.plot(kind="bar")

plt.title("Movies by Genre")

plt.savefig("charts/genre_chart.png")

plt.show()