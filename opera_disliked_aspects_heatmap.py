import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
from textwrap import wrap

# Read and process the data
df = pd.read_csv('Brazil Retention Survey.csv')
df_clean = df.iloc[1:].copy()

# Create mappings for disliked aspects
dislike_mapping = {
    54: "Confusing menu with too many options",
    55: "Can't find features easily",
    56: "Features don't deliver what they promise",
    57: "Lack of features",
    58: "Unexpected errors and bugs",
    59: "Don't feel safe using the browser",
    60: "Incompatibility with some websites",
    61: "Design and organization",
    62: "Newsfeed",
    63: "Browser is too slow",
    64: "Don't like the initial page",
    65: "Nothing I don't like",  # Move positive response to end
    66: "Other"  # Keep Other at the end of the mapping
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
dislikes = []

for idx, row in df_clean.iterrows():
    # Find age group
    age = None
    for col, age_group in age_mapping.items():
        if pd.notna(row[col]):
            age = age_group
            break
    
    # Find disliked aspects
    if age:
        for col_idx, dislike in dislike_mapping.items():
            if pd.notna(row.iloc[col_idx]):
                ages.append(age)
                dislikes.append(dislike)

# Create DataFrame and crosstab
data_df = pd.DataFrame({'Age Group': ages, 'Disliked Aspect': dislikes})
crosstab = pd.crosstab(data_df['Age Group'], data_df['Disliked Aspect'])

# Sort age groups
age_order = ['Below 15', '15 - 17', '18 - 24', '25 - 29', '30 - 34', '35 - 44', '45 -54', '55+']
crosstab = crosstab.reindex(age_order)

# Sort columns by total count, but put special categories at the end
if 'Other' in crosstab.columns or 'Nothing I don\'t like' in crosstab.columns:
    # Store and remove special columns
    special_cols = {}
    for col in ['Nothing I don\'t like', 'Other']:  # Order matters here
        if col in crosstab.columns:
            special_cols[col] = crosstab[col]
            crosstab = crosstab.drop(col, axis=1)
    
    # Sort remaining columns by total count
    col_order = crosstab.sum().sort_values(ascending=False).index
    crosstab = crosstab[col_order]
    
    # Add back special columns in desired order
    for col in ['Nothing I don\'t like', 'Other']:  # Order matters here
        if col in special_cols:
            crosstab = pd.concat([crosstab, special_cols[col]], axis=1)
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
plt.title('Aspects Users Don\'t Like About Opera Browser by Age Group\n(Count and % within age group)', 
          pad=20, fontsize=16, fontweight='bold')
plt.xlabel('Disliked Aspect', labelpad=15, fontsize=12)
plt.ylabel('Age Group', labelpad=15, fontsize=12)

# Save plot
plt.tight_layout()
plt.savefig('opera_disliked_aspects_heatmap.png', bbox_inches='tight', dpi=300, pad_inches=0.5) 