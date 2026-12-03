import pandas as pd

# Load the data 
df = pd.read_csv("data/deliverables_register_messy.csv")

# Explore the data
print(df.head(10))
print()
df.info()
print()
print(df.isna().sum())
print()
print(df["Status"].value_counts(dropna=False))

#Remove fully blank rows
print()
df = df.dropna(how="all")
print(len(df))