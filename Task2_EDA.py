import pandas as pd

df = pd.read_csv("books.csv")

print("\nDataset Info")
print(df.info())

print("\nMissing Values")
print(df.isnull().sum())

df["Price"] = df["Price"].str.replace(r"[^0-9.]", "", regex=True)
df["Price"] = pd.to_numeric(df["Price"])

print("\nMean Price")
print(df["Price"].mean())

print("\nMax Price")
print(df["Price"].max())

print("\nMin Price")
print(df["Price"].min())