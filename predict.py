import joblib
from feature_extractor import extract_features

# Load trained model
model = joblib.load("password_model.pkl")

LABELS = {
    0: "Weak",
    1: "Medium",
    2: "Strong"
}

def predict_password(password):
    features = extract_features(password)

    prediction = model.predict([features])[0]

    return LABELS[int(prediction)]