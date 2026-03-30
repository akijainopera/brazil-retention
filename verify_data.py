import pandas as pd

# Read the CSV file
df = pd.read_csv('Brazil Retention Survey.csv')

# Print the first few rows of the raw data
print("First few rows of raw data:")
print(df.head().to_string())

# Print column names
print("\nColumn names:")
for i, col in enumerate(df.columns):
    print(f"{i}: {col}")

# Print unique values in the first row (header)
print("\nUnique values in first row (header):")
for col in df.columns:
    val = df.iloc[0][col]
    if pd.notna(val):
        print(f"{col}: {val}")

# Print value counts for age-related columns
print("\nValue counts for age-related columns:")
for col in df.columns[99:107]:  # Columns 99-106
    print(f"\n{col}:")
    print(df[col].value_counts().head()) 