import numpy as np
import pandas as pd
from sklearn.impute import KNNImputer


def clean_pipeline(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    df = df.dropna(subset=['pl_name', 'pl_rade'])

    mask = df['pl_masse'].isna() & df['pl_rade'].notna()

    df.loc[mask, 'pl_masse'] = (
        df.loc[mask, 'pl_rade'] ** 2.06
    )

    for col in ['pl_eqt', 'pl_insol']:
        df[col] = df.groupby('discoverymethod')[col].transform(
            lambda x: x.fillna(x.median())
        )

    knn_cols = ['st_teff', 'st_rad', 'st_mass']

    imputer = KNNImputer(n_neighbors=5)

    df[knn_cols] = imputer.fit_transform(df[knn_cols])

    df = df[df['pl_rade'] > 0]

    df = df[df['st_teff'].between(2000, 50000)]

    df = df[df['pl_eqt'].between(50, 5000)]

    df['disc_year'] = df['disc_year'].fillna(0).astype(int)

    print(f'After cleaning: {df.shape}')

    return df.reset_index(drop=True)