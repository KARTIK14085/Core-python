import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("submission.csv")

print("Duplicates Before:", df.duplicated().sum())

df = df.drop_duplicates()

print("Duplicates After:", df.duplicated().sum())

print("Dataset Shape After Removing Duplicates:", df.shape)
df.to_csv("cleaned_sources.csv", index=False)

print("Duplicate Records Removed Successfully!")
