import chromadb
import pandas as pd
from sentence_transformers import SentenceTransformer
def build_descriptions(df: pd.DataFrame):
descriptions = []
for _, row in df.iterrows():
text = (
f"{row['pl_name']} is an exoplanet orbiting "
f"{row['hostname']}. "
f"Radius: {row['pl_rade']:.2f}. "
f"Temperature: {row['pl_eqt']:.0f} K. "
f"ESI Score: {row['esi_score']:.3f}."
)
descriptions.append(text)
return descriptions
def build_vector_database():
df = pd.read_parquet(
'data/processed/planets_clean.parquet'
)
descriptions = build_descriptions(df)
model = SentenceTransformer(
'all-MiniLM-L6-v2'
)
embeddings = model.encode(
descriptions,
show_progress_bar=True
)
client = chromadb.PersistentClient(
path='data/external/chroma'
)

collection = client.get_or_create_collection(
'exoplanets'
)
collection.add(
documents=descriptions,
embeddings=embeddings.tolist(),
ids=[f'planet_{i}' for i in range(len(df))]
)
print('Vector database created successfully')
if __name__ == '__main__':
build_vector_database()