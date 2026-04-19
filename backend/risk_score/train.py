import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
import joblib

# Load dataset
data = pd.read_csv("../../data/training/risk_training_data.csv")

# Split features and labels
X = data.drop("risk_label", axis=1)
y = data["risk_label"]

# Encode labels
le = LabelEncoder()
y_encoded = le.fit_transform(y)

# Train/test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y_encoded, test_size=0.2, random_state=42
)

# Train model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Save model
joblib.dump(model, "propchain_risk_model.pkl")
joblib.dump(le, "label_encoder.pkl")

print("✅ Model trained and saved!")

# Evaluate
accuracy = model.score(X_test, y_test)
print(f"📊 Model Accuracy: {accuracy:.2f}")