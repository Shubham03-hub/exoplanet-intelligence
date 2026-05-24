from pathlib import Path
import pandas as pd

USECOLS = [
    'pl_name',
    'hostname',
    'discoverymethod',
    'disc_year',
    'pl_orbper',
    'pl_rade',
    'pl_masse',
    'pl_eqt',
    'pl_insol',
    'pl_orbeccen',
    'st_teff',
    'st_rad',
    'st_mass',
    'st_met',
    'sy_dist',
    'ra',
    'dec',
    'default_flag'
]


def load_raw_data(path: str = 'data/raw/planets.csv') -> pd.DataFrame:
    df = pd.read_csv(
        path,
        comment='#',
        usecols=USECOLS,
        low_memory=False
    )

    print(f'Loaded shape: {df.shape}')
    return df


def deduplicate(df: pd.DataFrame) -> pd.DataFrame:
    if 'default_flag' in df.columns:
        df = df[df['default_flag'] == 1]

    df = df.drop_duplicates(
        subset='pl_name',
        keep='first'
    ).reset_index(drop=True)

    print(f'Deduplicated shape: {df.shape}')
    return df