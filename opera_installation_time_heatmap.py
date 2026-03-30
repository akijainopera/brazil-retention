import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# Read and process the data
df = pd.read_csv('Brazil Retention Survey.csv')
df_clean = df.iloc[1:].copy()

# Create mapping for installation time
installation_time_mapping = {
    96: "Less than a month",
    97: "1 - 3 months",
    98: "4 - 12 months",
    99: "Between 1 and 2 years",
    100: "More than 2 years"
}

# Create mapping for age groups
age_mapping = {
    'How old are you?': 'Below 15',
    'Unnamed: 100': '15 - 17',
    'Unnamed: 101': '18 - 24',
    'Unnamed: 102': '25 - 29',
    'Unnamed: 103': '30 - 34',
    'Unnamed: 104': '35 - 44',
    'Unnamed: 105': '45 -54',
    'Unnamed: 106': '55+'
}

# Process data
ages = []
installation_times = []

for idx, row in df_clean.iterrows():
    # Find age group
    age = None
    for col, age_group in age_mapping.items():
        if pd.notna(row[col]):
            age = age_group
            break
    
    # Find installation time
    if age:
        for col_idx, time in installation_time_mapping.items():
            if pd.notna(row.iloc[col_idx]):
                ages.append(age)
                installation_times.append(time)

# Create DataFrame and crosstab
data_df = pd.DataFrame({'Age Group': ages, 'Installation Time': installation_times})
crosstab = pd.crosstab(data_df['Age Group'], data_df['Installation Time'])

# Sort age groups
age_order = ['Below 15', '15 - 17', '18 - 24', '25 - 29', '30 - 34', '35 - 44', '45 -54', '55+']
crosstab = crosstab.reindex(age_order)

# Sort columns by installation time order
time_order = ["Less than a month", "1 - 3 months", "4 - 12 months", "Between 1 and 2 years", "More than 2 years"]
crosstab = crosstab[time_order]

# Calculate percentages
pct = crosstab.div(crosstab.sum(axis=1), axis=0) * 100

# Create annotations
annotations = []
for i in range(len(crosstab)):
    row_annot = []
    for j in range(len(crosstab.columns)):
        count = crosstab.iloc[i, j]
        percentage = pct.iloc[i, j]
        row_annot.append(f'{count}\n({percentage:.1f}%)')
    annotations.append(row_annot)

# Create plot
plt.figure(figsize=(20, 10))

# Create heatmap
sns.heatmap(pct,
            annot=annotations,
            fmt='',
            cmap='Purples',
            annot_kws={'size': 8},
            cbar_kws={'label': 'Percentage of Respondents'})

# Format labels
plt.xticks(np.arange(len(crosstab.columns)) + 0.5, crosstab.columns, rotation=45, ha='right')
plt.yticks(np.arange(len(crosstab.index)) + 0.5, crosstab.index, rotation=0)

# Add title and labels
plt.title('Opera Browser Installation Time by Age Group\n(Count and % within age group)', 
          pad=20, fontsize=16, fontweight='bold')
plt.xlabel('Installation Time', labelpad=15, fontsize=12)
plt.ylabel('Age Group', labelpad=15, fontsize=12)

# Save plot
plt.tight_layout()
plt.savefig('opera_installation_time_heatmap.png', bbox_inches='tight', dpi=300, pad_inches=0.5) 