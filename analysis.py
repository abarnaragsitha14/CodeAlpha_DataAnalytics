import pandas as pd

df = pd.read_csv("books_dataset.csv")

df["Price"] = df["Price"].str.replace(r"[^\d.]", "", regex=True)

df["Price"] = pd.to_numeric(df["Price"])

print(df.head())
print(df["Price"].describe())
print("Average Price =", df["Price"].mean())
print("Maximum Price =", df["Price"].max())
print("Minimum Price =", df["Price"].min())