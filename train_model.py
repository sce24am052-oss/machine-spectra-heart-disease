"""
Training template for MACHINE SPECTRA.

Expected dataset:
    data/heart_disease.csv

Update TARGET_COLUMN and feature names to match your dataset.
The script saves a trained scikit-learn pipeline to model/heart_disease_model.pkl.
"""

from pathlib import Path
import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, roc_auc_score

DATA = Path("data/heart_disease.csv")
MODEL = Path("model/heart_disease_model.pkl")
TARGET_COLUMN = "target"

df = pd.read_csv(DATA)
X = df.drop(columns=[TARGET_COLUMN])
y = df[TARGET_COLUMN]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42, stratify=y
)

pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler()),
    ("classifier", LogisticRegression(max_iter=2000)),
])

pipeline.fit(X_train, y_train)
pred = pipeline.predict(X_test)
prob = pipeline.predict_proba(X_test)[:, 1]

print("Accuracy:", accuracy_score(y_test, pred))
print(classification_report(y_test, pred))
print("ROC-AUC:", roc_auc_score(y_test, prob))

MODEL.parent.mkdir(exist_ok=True)
joblib.dump(pipeline, MODEL)
print(f"Saved model to {MODEL}")
