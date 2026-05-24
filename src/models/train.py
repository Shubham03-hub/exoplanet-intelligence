import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import RobustScaler
from sklearn.pipeline import Pipeline
from sklearn.metrics import (
    classification_report,
    roc_auc_score
)

from xgboost import XGBClassifier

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


def train_model():
    df = pd.read_parquet(
        'data/processed/planets_clean.parquet'
    )

    X = df[FEATURES]
    y = df['habitable']

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    pos_weight = (
        (y_train == 0).sum() /
        (y_train == 1).sum()
    )
    
     model = Pipeline([
        ('scaler', RobustScaler()),
        ('clf', XGBClassifier(
            n_estimators=300,
            max_depth=6,
            learning_rate=0.05,
            scale_pos_weight=pos_weight,
            subsample=0.8,
            colsample_bytree=0.8,
            random_state=42,
            eval_metric='auc'
        ))
    ])

    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    y_prob = model.predict_proba(X_test)[:, 1]

    print(classification_report(y_test, y_pred))

    print(
        'ROC-AUC:',
        roc_auc_score(y_test, y_prob)
    )

    joblib.dump(
        model,
        'models/saved/xgb_habitable.pkl'
    )

    print('Model saved successfully')


if __name__ == '__main__':
    train_model()