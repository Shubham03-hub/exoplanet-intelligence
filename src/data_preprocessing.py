import pandas as pd
from pathlib import Path

data = {
    "planet_name": [
        "Kepler-22b",
        "HD 209458 b",
        "TRAPPIST-1e",
        "Proxima Cen b",
        "WASP-12b",
        "Kepler-452b",
        "TOI-700d",
        "Gliese 667 Cc",
        "Kepler-186f",
        "LHS 1140 b"
    ],

    "discovery_year": [
        2011, 1999, 2017, 2016, 2008,
        2015, 2020, 2011, 2014, 2017
    ],

    "planet_radius": [
        2.4, 1.38, 0.92, 1.10, 1.79,
        1.63, 1.19, 1.54, 1.11, 1.73
    ],

    "planet_mass": [
        36.0, 220.0, 0.77, 1.27, 450.0,
        5.0, 1.72, 3.8, 1.4, 6.98
    ],

    "orbital_period": [
        289.9, 3.5, 6.1, 11.2, 1.09,
        385.0, 37.4, 28.1, 129.9, 24.7
    ],

    "distance_from_earth": [
        600, 159, 39, 4.2, 1410,
        1400, 101, 23.6, 492, 40
    ],

    "star_temperature": [
        5518, 6075, 2559, 3042, 6300,
        5757, 3480, 3700, 3788, 3216
    ],

    "planet_type": [
        "Super Earth",
        "Gas Giant",
        "Rocky",
        "Rocky",
        "Gas Giant",
        "Super Earth",
        "Rocky",
        "Super Earth",
        "Rocky",
        "Super Earth"
    ]
}

df = pd.DataFrame(data)

Path("data/processed").mkdir(parents=True, exist_ok=True)

df.to_parquet(
    "data/processed/exoplanets_processed.parquet",
    index=False
)

print("Dataset created successfully!")
