import joblib
import pandas as pd


class RiskScorer:

    def __init__(self):
        self.model = joblib.load("propchain_risk_model.pkl")
        self.le = joblib.load("label_encoder.pkl")

        # Define feature order ONCE
        self.feature_order = [
            "ownership_clarity", "num_owners", "has_will", "family_disputes",
            "pending_cases", "injunction", "encumbrance", "mortgage_active",
            "years_of_ownership", "property_value", "undervaluation_flag",
            "missing_documents", "legal_heir_issue", "title_chain_break",
            "court_history_count"
        ]

    def validate_input(self, features_dict):
        missing = [f for f in self.feature_order if f not in features_dict]

        if missing:
            raise ValueError(f"Missing features: {missing}")

    def predict(self, features_dict):
        # ✅ Validate input
        self.validate_input(features_dict)

        # ✅ Convert to DataFrame (fixes sklearn warning)
        X = pd.DataFrame([features_dict])[self.feature_order]

        # ✅ Predict
        probs = self.model.predict_proba(X)[0]
        pred = self.model.predict(X)[0]

        label = self.le.inverse_transform([pred])[0]
        score = int(max(probs) * 100)

        return {
            "risk_score": score,
            "risk_label": label,
            "probabilities": probs.tolist()
        }


# ---------------- TEST ----------------
if __name__ == "__main__":
    scorer = RiskScorer()

    test_input = {
        "ownership_clarity": 0,
        "num_owners": 3,
        "has_will": 0,
        "family_disputes": 1,
        "pending_cases": 2,
        "injunction": 1,
        "encumbrance": 1,
        "mortgage_active": 1,
        "years_of_ownership": 10,
        "property_value": 50,
        "undervaluation_flag": 1,
        "missing_documents": 1,
        "legal_heir_issue": 1,
        "title_chain_break": 1,
        "court_history_count": 4
    }

    result = scorer.predict(test_input)

    print("\n🤖 ML Risk Result:\n")
    print(result)