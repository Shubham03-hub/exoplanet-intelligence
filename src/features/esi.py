import numpy as np
import pandas as pd

EARTH = {
    'pl_rade': 1.0,
    'pl_eqt': 255.0,
    'pl_insol': 1.0,
    'pl_masse': 1.0
}

WEIGHTS = {
    'pl_rade': 0.57,
    'pl_eqt': 5.58,
    'pl_insol': 0.70,
    'pl_masse': 1.07
}


def compute_esi(df: pd.DataFrame) -> pd.Series:
    esi = np.ones(len(df))

    n = len(EARTH)

    for col, earth_val in EARTH.items():
        if col not in df.columns:
            continue

        weight = WEIGHTS[col]

        term = 1 - np.abs(
            (df[col] - earth_val) /
            (df[col] + earth_val)
        )

        esi *= term ** (weight / n)

    return esi.round(4)



def label_habitable(df: pd.DataFrame) -> pd.Series:
    return (
        df['pl_rade'].between(0.5, 2.0) &
        df['pl_eqt'].between(180, 310) &
        df['pl_insol'].between(0.25, 1.5) &
        df['st_teff'].between(3700, 7200)
    ).astype(int)