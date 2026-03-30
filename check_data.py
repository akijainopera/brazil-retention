import pandas as pd

# Read the CSV file
df = pd.read_csv('Brazil Retention Survey.csv')

# Get the first row which contains the actual column names
header_row = df.iloc[0]

# Print the age-related columns
age_columns = df.columns[100:107]
print("\nAge columns:")
for col in age_columns:
    print(f"{col}: {header_row[col]}")

# Create a new DataFrame with proper column names
df_clean = df.iloc[1:].copy()

# Print the first few rows of age data
print("\nFirst few rows of age data:")
print(df_clean[age_columns].head(10))

# Count non-null values in each age column
print("\nCount of non-null values in each age column:")
print(df_clean[age_columns].count())

# Create a mapping of column indices to their actual names
discovery_columns = {
    7: "Play Store/App Store",
    8: "Searching online - read a news article/ Blog post / Review",
    9: "Other Opera products on my devices",
    10: "Online ad",
    11: "Opera's social media/online community",
    12: "Recommended by an influencer",
    13: "Shake & Win Campaign",
    14: "#OperaMeNota Competition",
    15: "Brasilidades by Opera - Wallpaper Competition",
    16: "Opera Rewards",
    17: "It came pre-installed on my device",
    18: "Other"
}

# For each row, find which discovery method was used
df_clean['Discovery Method'] = None
for idx, row in df_clean.iterrows():
    for col_idx, method in discovery_columns.items():
        if pd.notna(row.iloc[col_idx]):
            df_clean.at[idx, 'Discovery Method'] = method
            break
    if pd.isna(df_clean.at[idx, 'Discovery Method']) and pd.notna(row.iloc[6]):
        df_clean.at[idx, 'Discovery Method'] = "A friend, family or colleague recommended it"

# Print value counts
print("\nDiscovery method counts:")
print(df_clean['Discovery Method'].value_counts()) 