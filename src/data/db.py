import pandas as pd
from sqlalchemy import create_engine


def save_to_sqlite(
    df: pd.DataFrame,
    db_path: str = 'data/external/exoplanets.db'
):
    engine = create_engine(f'sqlite:///{db_path}')

    df.to_sql(
        'planets',
        engine,
        if_exists='replace',
        index=False
    )

    print('Database saved successfully')

    return engine