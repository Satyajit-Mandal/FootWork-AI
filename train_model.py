import pandas as pd
import joblib
from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score

from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier

# -----------------------------------
# Paths
# -----------------------------------

BASE_DIR = Path(__file__).parent

DATA_PATH = BASE_DIR / "data" / "placementdata.csv"
MODEL_DIR = BASE_DIR / "models"

MODEL_DIR.mkdir(exist_ok=True)

# -----------------------------------
# Load Dataset
# -----------------------------------

df = pd.read_csv(DATA_PATH)

print("\nDataset Loaded Successfully!\n")

# -----------------------------------
# Rename Columns
# -----------------------------------

df.rename(columns={
    "Workshops/Certifications": "Certifications"
}, inplace=True)

# -----------------------------------
# Encode Categorical Features
# -----------------------------------

df["ExtracurricularActivities"] = df["ExtracurricularActivities"].map({
    "Yes":1,
    "No":0
})

df["PlacementTraining"] = df["PlacementTraining"].map({
    "Yes":1,
    "No":0
})

df["PlacementStatus"] = df["PlacementStatus"].map({
    "Placed":1,
    "NotPlaced":0
})

# -----------------------------------
# Drop Student ID
# -----------------------------------

df.drop("StudentID", axis=1, inplace=True)

# -----------------------------------
# Feature List
# -----------------------------------

FEATURES = [
    "CGPA",
    "Internships",
    "Projects",
    "Certifications",
    "AptitudeTestScore",
    "SoftSkillsRating",
    "ExtracurricularActivities",
    "PlacementTraining",
    "SSC_Marks",
    "HSC_Marks"
]

X = df[FEATURES]
y = df["PlacementStatus"]

# -----------------------------------
# Split Data
# -----------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# -----------------------------------
# Scale Data
# -----------------------------------

scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# -----------------------------------
# Models
# -----------------------------------

models = {

    "Logistic Regression": LogisticRegression(),

    "Random Forest": RandomForestClassifier(
        n_estimators=300,
        random_state=42
    ),

    "XGBoost": XGBClassifier(
        n_estimators=300,
        max_depth=6,
        learning_rate=0.05,
        subsample=0.8,
        colsample_bytree=0.8,
        eval_metric="logloss",
        random_state=42
    )
}

best_model = None
best_accuracy = 0

print("\nTraining Models...\n")

for name, model in models.items():

    model.fit(X_train_scaled, y_train)

    predictions = model.predict(X_test_scaled)

    accuracy = accuracy_score(y_test, predictions)

    print(f"{name}: {accuracy:.4f}")

    if accuracy > best_accuracy:
        best_accuracy = accuracy
        best_model = model
        best_name = name

print("\n--------------------------------")
print(f"Best Model : {best_name}")
print(f"Accuracy   : {best_accuracy:.4f}")
print("--------------------------------\n")

# -----------------------------------
# Save Files
# -----------------------------------

joblib.dump(best_model, MODEL_DIR / "placement_model.pkl")
joblib.dump(scaler, MODEL_DIR / "scaler.pkl")
joblib.dump(FEATURES, MODEL_DIR / "features.pkl")

print("Models Saved Successfully!")