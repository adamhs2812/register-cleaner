import pandas as pd
from pathlib import Path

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

# Standardise Suitability
df["Suitability"] = df["Suitability"].str.upper().str.replace(" ", "")
print()
print(df["Suitability"].value_counts(dropna=False))

# Standardise Revision
df["Revision"] = df["Revision"].str.upper()
df["Revision"] = df["Revision"].str.replace(r"^([PC])(\d)$", r"\g<1>0\2", regex=True)
print()
print(df["Revision"].value_counts(dropna=False))

# Fix Document Number format
df["Document Number"] = df["Document Number"].str.upper().str.replace("_", "-")

parts = df["Document Number"].str.rsplit("-", n=1, expand=True)
df["Document Number"] = parts[0] + "-" + parts[1].str.zfill(4)

# Check every Document Number matches the naming convention
pattern = r"^[A-Z]{3}-[A-Z]{3}-[A-Z0-9]{2}-[A-Z0-9]{2}-[A-Z]{2}-[A-Z]-\d{4}$"
df["valid_doc_no"] = df["Document Number"].str.match(pattern, na=False)

print()
print(df["valid_doc_no"].value_counts())

# Convert date columns from text to real dates
print()
print(df["Due Date"].head(10))

for col in ["Due Date", "Submitted Date"]:
    df[col] = pd.to_datetime(df[col], format="mixed", dayfirst=True, errors="coerce")

print(df["Due Date"].head(10))

# Convert Comments from text to numbers
print()
print(df["Comments Count"].value_counts(dropna=False).head())

df["Comments Count"] = pd.to_numeric(df["Comments Count"], errors="coerce").astype("Int64")

print(df["Comments Count"].value_counts(dropna=False).head())

print()
df.info()

# Remove exact duplicate rows
print()
print(f"Rows before removing duplicates: {len(df)}")
df = df.drop_duplicates().reset_index(drop=True)
print(f"Rows after removing duplicates: {len(df)}")

# Flag document numbers that still appear more than once
df["duplicate_doc_no"] = df["Document Number"].duplicated(keep=False)
print(f"Duplicate document numbers left: {df['duplicate_doc_no'].sum()}")

# Flags
today = pd.Timestamp.today().normalize()

df["missing_owner"] = df["Owner"].isna()
df["missing_status"] = df["Status"].isna()
df["overdue"] = (df["Due Date"] < today) & (~df["Status"].isin(["Approved", "Superseded"]))
df["submitted_late"] = df["Submitted Date"] > df["Due Date"]

print()
print(df[["missing_owner", "missing_status", "overdue", "submitted_late"]].sum())

print()
print("Overdue by owner:")
print(df[df["overdue"]].groupby("Owner", dropna=False).size())

# Rows with data-quality problems
issues = df[
    ~df["valid_doc_no"]
    | df["missing_owner"]
    | df["missing_status"]
    | df["duplicate_doc_no"]
]

# Save outputs
Path("output").mkdir(exist_ok=True)
df.to_csv("output/clean_register.csv", index=False)
issues.to_csv("output/issues.csv", index=False)
df[df["overdue"]].to_csv("output/overdue.csv", index=False)

# Summary
print()
print(f"Clean register: {len(df)} rows")
print(f"Data issues:    {len(issues)} rows")
print(f"Overdue:        {df['overdue'].sum()} rows")