from pathlib import Path
from src.data.load_data import (
load_raw_data,
deduplicate
)
from src.data.clean_data import clean_pipeline
from src.features.esi import (
compute_esi,
label_habitable
)
from src.data.db import save_to_sqlite
def main():
df = load_raw_data()
df = deduplicate(df)
df = clean_pipeline(df)
df['esi_score'] = compute_esi(df)
df['habitable'] = label_habitable(df)
Path('data/processed').mkdir(
parents=True,
exist_ok=True
)
df.to_parquet(
'data/processed/planets_clean.parquet',
index=False
)
save_to_sqlite(df)
print('Pipeline completed successfully')
if __name__ == '__main__':
main()
