import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
from textwrap import wrap

# Read and process the data
df = pd.read_csv('Brazil Retention Survey.csv')
df_clean = df.iloc[1:].copy()

# Create mappings
discovery_mapping = {
    6: "A friend, family or colleague recommended it",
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
    18: "Other"  # Keep Other at the end of the mapping
}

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
methods = []

for idx, row in df_clean.iterrows():
    # Find age group
    age = None
    for col, age_group in age_mapping.items():
        if pd.notna(row[col]):
            age = age_group
            break
    
    # Find discovery methods
    if age:
        for col_idx, method in discovery_mapping.items():
            if pd.notna(row.iloc[col_idx]):
                ages.append(age)
                methods.append(method)

# Create DataFrame and crosstab
data_df = pd.DataFrame({'Age Group': ages, 'Discovery Method': methods})
crosstab = pd.crosstab(data_df['Age Group'], data_df['Discovery Method'])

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
plt.title('How Users Discovered Opera Browser by Age Group\n(Count and % within age group)', 
          pad=20, fontsize=16, fontweight='bold')
plt.xlabel('Source of Discovery', labelpad=15, fontsize=12)
plt.ylabel('Age Group', labelpad=15, fontsize=12)

# Save plot
plt.tight_layout()
plt.savefig('opera_discovery_heatmap.png', bbox_inches='tight', dpi=300, pad_inches=0.5) 