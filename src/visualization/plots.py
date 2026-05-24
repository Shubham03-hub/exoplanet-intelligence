import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import plotly.express as px
def create_visualizations():
df = pd.read_parquet(
'data/processed/planets_clean.parquet'
)
fig, ax = plt.subplots(figsize=(10, 4))
ax.hist(
df['pl_rade'].clip(0, 20),
bins=80,
alpha=0.8
)
ax.set_title('Planet Radius Distribution')
plt.tight_layout()
10
plt.savefig(
'outputs/plots/radius_distribution.png',
dpi=150
)
corr_features 

corr_features = [
'pl_rade',
'pl_masse',
'pl_eqt',
'pl_insol',
'st_teff',
'esi_score'
]
corr = df[corr_features].corr()
plt.figure(figsize=(8, 6))
sns.heatmap(
corr,
annot=True,
cmap='coolwarm'
)
plt.tight_layout()
plt.savefig(
'outputs/plots/correlation_heatmap.png',
dpi=150
)
fig = px.scatter(
df,
x='ra',
y='dec',
color='esi_score',
size='pl_rade',
hover_name='pl_name',
template='plotly_dark'
)
fig.write_html(
'outputs/plots/galaxy_map.html'
)
if __name__ == '__main__':
create_visualizations()
