import pandas as pd

df = pd.read_csv('data/streamlit_clustered_urls.csv')

# 1. Create a Summary DataFrame
summary = df.groupby('pattern_cluster').agg(
    Total_URLs=('url', 'count'),
    Avg_Score=('score', 'mean'),
    Dominant_Tier=('tier', lambda x: x.mode()[0] if not x.empty else 'N/A')
).reset_index()

summary['Avg_Score'] = summary['Avg_Score'].round(2)
summary.rename(columns={'pattern_cluster': 'Attack Type'}, inplace=True)
summary = summary.sort_values(by='Total_URLs', ascending=False)

# 2. Clean up the main data for the mentor
# Let's select the most relevant columns and sort them logically
export_df = df[['url', 'pattern_cluster', 'infra_cluster_id', 'score', 'tier', 'label']].copy()
export_df.rename(columns={
    'url': 'URL',
    'pattern_cluster': 'Attack Type',
    'infra_cluster_id': 'Infrastructure Group ID',
    'score': 'Threat Score',
    'tier': 'Severity Tier',
    'label': 'Model Label'
}, inplace=True)

# Sort by Attack Type, then by Infrastructure Group
export_df = export_df.sort_values(by=['Attack Type', 'Infrastructure Group ID'])

# 3. Save to Excel
output_file = 'Campaign_Analysis_Report.xlsx'
with pd.ExcelWriter(output_file, engine='openpyxl') as writer:
    summary.to_excel(writer, sheet_name='Summary Overview', index=False)
    export_df.to_excel(writer, sheet_name='Clustered URLs Data', index=False)

print(f"Successfully created {output_file}")
