import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

from feature_extractor import extract_features

# Load dataset
df = pd.read_csv(
    "dataset/password_strength.xlsx/data.csv",
    sep=",",
    header=0
)

print(df.head())
print(df.shape)

# Clean dataset
df = df.dropna()

df["password"] = df["password"].astype(str)
df["strength"] = df["strength"].astype(int)

print(df["strength"].value_counts())

# Feature Extraction
X = df["password"].apply(extract_features).tolist()
y = df["strength"]

print(f"Total Samples: {len(X)}")


# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Train Model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

accuracy = model.score(X_test, y_test)

print(f"Accuracy: {accuracy*100:.2f}%")

# Save Model
joblib.dump(model, "password_model.pkl")

print("Model saved successfully!")