import os
import joblib
import pandas as pd

from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier



BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "missions.csv")


df = pd.read_csv(DATA_PATH)


encoder = LabelEncoder()
df["destination"] = encoder.fit_transform(df["destination"])


X = df[["destination", "duration"]]
y = df["success"]


model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)


model.fit(X, y)


MODELS_DIR = os.path.join(BASE_DIR, "models")
os.makedirs(MODELS_DIR, exist_ok=True)


joblib.dump(model, os.path.join(MODELS_DIR, "mission_model.pkl"))


joblib.dump(encoder, os.path.join(MODELS_DIR, "label_encoder.pkl"))

print("✅ Model trained successfully!")