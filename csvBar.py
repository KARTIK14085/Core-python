import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("sources.csv")

print(df.head())

df.iloc[:,2].value_counts().head(5).plot(kind="bar")

plt.title("Bar Chart")
plt.xlabel("Categories")
plt.ylabel("Count")
plt.show()