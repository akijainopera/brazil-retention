import pandas as pd

# Read the CSV file
df = pd.read_csv('Brazil Retention Survey.csv')

# Print all column names
print("All columns in the CSV file:")
for col in df.columns:
    print(col) 