import pandas as pd

df = pd.read_csv('data/streamlit_clustered_urls.csv')

# Group by attack type (pattern_cluster)
print("# Campaign Clustering Output")
print("\n## URLs by Attack Type (Pattern Cluster)")
clusters = df.groupby('pattern_cluster')

for name, group in clusters:
    print(f"\n### {name}")
    print(f"**Total URLs in this cluster:** {len(group)}")
    print("**Sample URLs:**")
    for url in group['url'].head(5):
        print(f"- {url}")
    
    # Check associated infra clusters
    infra_clusters = group['infra_cluster_id'].unique()
    valid_infra = [i for i in infra_clusters if i != -1]
    
    if len(valid_infra) > 0:
        print("\n**Associated Infrastructure Clusters:**")
        for infra_id in valid_infra[:3]: # show top 3
            infra_group = df[df['infra_cluster_id'] == infra_id]
            print(f"- Infra Cluster {infra_id} ({len(infra_group)} total URLs associated). Sample:")
            for u in infra_group['url'].head(2):
                if u not in group['url'].head(5).values:
                    print(f"  - {u}")
