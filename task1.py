import pandas as pd

# Step 1: Load dataset
df = pd.read_csv("data.csv")
print("Original Data:")
print(df)

# Step 2: Handle Missing Values
df["Name"].fillna("Unknown", inplace=True)
df["Age"].fillna(df["Age"].mean(), inplace=True)
df["City"].fillna(df["City"].mode()[0], inplace=True)
df["Join_Date"].fillna("2023-01-01", inplace=True)

# Step 3: Remove Duplicate Rows
df.drop_duplicates(inplace=True)

# Step 4: Standardize Data Formats
df["City"] = df["City"].str.title()   # Normalize city names
df["Join_Date"] = pd.to_datetime(df["Join_Date"], errors='coerce') # Standardize date format

# Step 5: Save Cleaned Dataset
df.to_csv("cleaned_data.csv", index=False)

print("\nCleaned Data:")
print(df)
