import pandas as pd

# Read the CSV file
df = pd.read_csv('Brazil Retention Survey.csv')

# Print all column names
print("All columns:")
for i, col in enumerate(df.columns):
    print(f"{i}: {col}")

# Print the first few rows of all columns
print("\nFirst few rows of all columns:")
print(df.head(3).to_string())

# Create a clean DataFrame skipping the first row
df_clean = df.iloc[1:].copy()

# Print age distribution
print("\nAge group distribution:")
print(df_clean['How old are you?'].value_counts().sort_index())

# Print first few rows of age column to check data quality
print("\nFirst few rows of age column:")
print(df_clean['How old are you?'].head(10)) 