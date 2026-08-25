import pandas as pd

df = pd.read_csv("Titanic-Dataset.csv")


df = df.drop(columns = "Cabin")


mean_age = df.Age.mean()

df["Age"] = df["Age"].fillna(mean_age).astype(int)

df.fillna("S",inplace = True)

df.to_csv("titanic_cleaned.csv", index = False)
