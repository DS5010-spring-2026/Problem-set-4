import pandas as pd

df = pd.read_csv("IrisData.csv")

# first 10 and last 10 rows:
print("First 10 rows:")
print(df.head(10))
print()

print("Last 10 rows:")
print(df.tail(10))
print()

# Info about Data Frame:
print("Info:")
df.info()
print()

print("Describe:")
print(df.describe())
print()


#Finding rows with missing values and Masking:

null_mask = df.isnull()

# Finding rows where any column is missing:
rows_with_missing = null_mask.any(axis=1)

missing_rows = df[rows_with_missing]

print("Rows with missing values:")
print(missing_rows)
print()


# Droping rows with missing values:
df_clean = df.dropna()

print("Row count after dropping missing values:")
print(len(df_clean))
