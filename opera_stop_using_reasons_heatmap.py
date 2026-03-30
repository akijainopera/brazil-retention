import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
from textwrap import wrap

# Read and process the data
df = pd.read_csv('Brazil Retention Survey.csv')
df_clean = df.iloc[1:].copy()

# Create mappings for reasons to stop using
stop_reasons_mapping = {
    69: "Bad browsing performance",
    70: "Slow performance",
    71: "Lack of features",
    72: "Privacy concerns",
    73: "Difficult to use",
    74: "Bad experiences with Opera Rewards",
    75: "Initial page has too much information",
    76: "Prefer another browser",
    77: "Other"  # Keep Other at the end of the mapping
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
reasons = []

for idx, row in df_clean.iterrows():
    # Find age group
    age = None
    for col, age_group in age_mapping.items():
        if pd.notna(row[col]):
            age = age_group
            break
    
    # Find stop using reasons
    if age:
        for col_idx, reason in stop_reasons_mapping.items():
            if pd.notna(row.iloc[col_idx]):
                ages.append(age)
                reasons.append(reason)

# Create DataFrame and crosstab
data_df = pd.DataFrame({'Age Group': ages, 'Stop Using Reason': reasons})
crosstab = pd.crosstab(data_df['Age Group'], data_df['Stop Using Reason'])

# Sort age groups
age_order = ['Below 15', '15 - 17', '18 - 24', '25 - 29', '30 - 34', '35 - 44', '45 -54', '55+']
crosstab = crosstab.reindex(age_order)

# Sort columns by total count, but put "Other" at the end
if 'Other' in crosstab.columns:
    other_col = crosstab['Other']
    crosstab_without_other = crosstab.drop('Other', axis=1)
    col_order = crosstab_without_other.sum().sort_values(ascending=False).index
    crosstab = pd.concat([crosstab[col_order], other_col], axis=1)
else:
    col_order = crosstab.sum().sort_values(ascending=False).index
    crosstab = crosstab[col_order]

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
            cmap='YlOrRd',
            annot_kws={'size': 8},
            cbar_kws={'label': 'Percentage of Respondents'})

# Format labels
wrapped_labels = ['\n'.join(wrap(str(col), width=15)) for col in crosstab.columns]
plt.xticks(np.arange(len(crosstab.columns)) + 0.5, wrapped_labels, rotation=45, ha='right')
plt.yticks(np.arange(len(crosstab.index)) + 0.5, crosstab.index, rotation=0)

# Add title and labels
plt.title('Main Reasons Users Might Stop Using Opera Browser by Age Group\n(Count and % within age group)', 
          pad=20, fontsize=16, fontweight='bold')
plt.xlabel('Reason for Stopping', labelpad=15, fontsize=12)
plt.ylabel('Age Group', labelpad=15, fontsize=12)

# Save plot
plt.tight_layout()
plt.savefig('opera_stop_using_reasons_heatmap.png', bbox_inches='tight', dpi=300, pad_inches=0.5) 