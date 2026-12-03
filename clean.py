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

# Remove fully blank rows
print()
df = df.dropna(how="all")
print(len(df))

# Strip spaces from the start and end of every text value
df = df.apply(lambda col: col.str.strip())

# Standardise Status
status_map = {
    "approved": "Approved", 
    "in review": "In Review", 
    "review": "In Review", 
    "for review": "In Review",
    "draft": "Draft", 
    "rejected": "Rejected", 
    "superseded": "Superseded",
}
df["Status"] = df["Status"].str.lower().map(status_map)

print()
print(df["Status"].value_counts(dropna=False))

# Standardise Owner
df["Owner"] = df["Owner"].str.title()
df["Owner"] = df["Owner"].replace({"J. Okafor": "James Okafor"})

print()
print(df["Owner"].value_counts(dropna=False))