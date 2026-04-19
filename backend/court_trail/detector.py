import json
import os
import hashlib
from rapidfuzz import fuzz


class CourtTrailDetector:

    def __init__(self):
        self.db_path = os.path.join(
            os.path.dirname(__file__),
            "../../data/mock_db/ecourts_mock_responses.json"
        )

        with open(self.db_path, "r") as f:
            self.cases = json.load(f)

    def normalize_name(self, name):
        return name.lower().strip()

    def hash_name(self, name):
        return hashlib.sha256(name.encode()).hexdigest()

    def find_cases(self, owner_name):
        matches = []
        owner_norm = self.normalize_name(owner_name)

        for case in self.cases:
            db_name = self.normalize_name(case["party_name"])

            score = fuzz.partial_ratio(owner_norm, db_name)

            if score >= 82:
                case_copy = case.copy()
                case_copy["match_score"] = score
                case_copy["hashed_name"] = self.hash_name(db_name)
                matches.append(case_copy)

        return matches

    def assess_risk(self, cases):
        risk = {
            "has_cases": False,
            "pending_cases": 0,
            "injunction": False,
            "risk_level": "LOW"
        }

        if not cases:
            return risk

        risk["has_cases"] = True

        for case in cases:
            if case["status"] == "pending":
                risk["pending_cases"] += 1

            if case.get("injunction"):
                risk["injunction"] = True

        # Risk logic
        if risk["injunction"] or risk["pending_cases"] > 1:
            risk["risk_level"] = "HIGH"
        elif risk["pending_cases"] == 1:
            risk["risk_level"] = "MEDIUM"

        return risk


# TEST
if __name__ == "__main__":
    detector = CourtTrailDetector()

    owner = "Suresh B"

    cases = detector.find_cases(owner)
    risk = detector.assess_risk(cases)

    print("\n📂 Matched Cases:\n", cases)
    print("\n⚖️ Court Risk:\n", risk)