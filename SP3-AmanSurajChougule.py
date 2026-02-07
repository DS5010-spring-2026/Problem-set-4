import pandas as pd

# Data frame from problem 2:
data = {
    "Subjects": ["Math", "Science", "English", "Arts"],
    "2019": [88, 85, 90, 70],
    "2020": [92, 87, 85, 75],
    "2021": [94, 89, 88, 80]
}

df = pd.DataFrame(data)
df = df.set_index("Subjects")

print("Original DataFrame:")
print(df)
print()

# Increasing all grades in 2019 by 3:
df["2019"] = df["2019"] + 3
print("After adding 3 to 2019:")
print(df)
print()

# Changing Math grade for 2021 to 95:
df.loc["Math", "2021"] = 95
print("After updating Math 2021 to 95:")
print(df)
print()

# Adding new column "Mean" and sort alphabetically by subject
df["Mean"] = df.mean(axis=1)
df = df.sort_index()
print("After adding Mean and sorting:")
print(df)
print()

# Lowest grade in 2020:
lowest_2020 = df["2020"].min()
print("Lowest grade in 2020:", lowest_2020)
print()

# Science and Arts drop:
df = df.drop(["Science", "Arts"])
print("After dropping Science and Arts:")
print(df)
print()

# Column 2021 drop:
df = df.drop(columns=["2021"])
print("After dropping 2021 column:")
print(df)
