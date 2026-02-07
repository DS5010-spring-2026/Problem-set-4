import pandas as pd

"""Continuing from Problem 4 final state to keep the veriables
relavent in this file"""
df = pd.read_csv("IrisData.csv")
df = df.dropna()

# Frequent species:
print("Species frequency:")
print(df["species"].value_counts())
print()

# Duplicated rows:
print("Duplicated rows:")
print(df[df.duplicated()])
print()

# Filtering sepal_length > 5 and sepal_width > 3:
filtered = df[(df["sepal_length"] > 5) & (df["sepal_width"] > 3)]
print("Filtered data:")
print(filtered)
print()

# Index of maximum value for each numeric column:
print("Index of maximum values:")
print(df.idxmax(numeric_only=True))
print()

# Covariance and correlation (numeric columns only):
numeric_df = df.select_dtypes(include="number")

print("Covariance matrix:")
print(numeric_df.cov())
print()

corr_matrix = numeric_df.corr()
print("Correlation matrix:")
print(corr_matrix)
print()

# Most correlated with sepal_length (excluding itself):
most_corr = corr_matrix["sepal_length"].drop("sepal_length")
print("Most correlated with sepal_length:")
print(most_corr.idxmax())
