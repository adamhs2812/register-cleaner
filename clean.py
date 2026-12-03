import pandas as pd

df = pd.read_csv("data/deliverables_register_messy.csv")

print(df.head(10))
print()
df.info()
print()
print(df.isna().sum())
print()
print(df["Status"].value_counts(dropna=False))
print()
df = df.dropna(how="all")
print(len(df))