import joblib
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.metrics import (
    RocCurveDisplay,
    PrecisionRecallDisplay,
    ConfusionMatrixDisplay
)

FEATURES = [
    'pl_rade',
    'pl_masse',
    'pl_eqt',
    'pl_insol',
    'pl_orbper',
    'st_teff',
    'st_rad',
    'st_mass',
    'esi_score'
]


def evaluate_model():
    df = pd.read_parquet(
        'data/processed/planets_clean.parquet'
    )

    model = joblib.load(
        'models/saved/xgb_habitable.pkl'
    )

    X = df[FEATURES]
    y = df['habitable']

    y_pred = model.predict(X)
    y_prob = model.predict_proba(X)[:, 1]

    fig, axes = plt.subplots(1, 3, figsize=(18, 5))

    RocCurveDisplay.from_predictions(
        y,
        y_prob,
        ax=axes[0]
    )

    PrecisionRecallDisplay.from_predictions(
        y,
        y_prob,
        ax=axes[1]
    )
    
    ConfusionMatrixDisplay.from_predictions(
y,
y_pred,
ax=axes[2]
)
plt.tight_layout()
plt.savefig(
'outputs/plots/model_evaluation.png',
dpi=150
)
if __name__ == '__main__':
evaluate_model()
