import pandas as pd

data = {
    "Subjects": ["Math", "Science", "English", "Arts"],
    "2019": [88, 85, 90, 70],
    "2020": [92, 87, 85, 75],
    "2021": [94, 89, 88, 80]
}

df = pd.DataFrame(data)

df = df.set_index("Subjects")
print("Full DataFrame:")
print(df)
print()

print("Rows: Math and English:")
print(df.loc[["Math", "English"]])
print()

print("Sliced rows Math to English and columns 2019 to 2021:")
print(df.loc["Math":"English", "2019":"2021"])
print()

print("Rows at positions 0 and 2:")
print(df.iloc[[0, 2]])
print()

print("First 3 rows and first 3 columns:")
print(df.iloc[0:3, 0:3])
