import json
import os


class FamilyTreeBuilder:

    def __init__(self):
        base_dir = os.path.dirname(__file__)

        # Load HSA rules
        self.rules_path = os.path.join(base_dir, "../../data/legal/hsa_rules.json")
        with open(self.rules_path, "r") as f:
            self.rules = json.load(f)

        # Load demo cases (fallback)
        self.demo_path = os.path.join(base_dir, "../../data/demo_cases")

    def load_demo_family(self, survey_number):
        mapping = {
            "45/2": "case_01_clean.json",
            "78/1": "case_02_litigation.json",
            "22/5": "case_03_mortgage.json",
            "11/9": "case_04_heirship.json",
            "66/3": "case_05_undervaluation.json"
        }

        file_name = mapping.get(survey_number)
        if not file_name:
            return None

        file_path = os.path.join(self.demo_path, file_name)

        with open(file_path, "r") as f:
            data = json.load(f)

        return data.get("family_tree")

    def validate_heirs(self, family_tree):
        if not family_tree:
            return {
                "valid": False,
                "reason": "No family data"
            }

        heirs = family_tree.get("legal_heirs", [])
        disputes = family_tree.get("disputes", False)

        result = {
            "valid": True,
            "heir_count": len(heirs),
            "disputes": disputes,
            "risk_level": "LOW"
        }

        # Apply HSA rules (simplified logic)
        if disputes:
            result["risk_level"] = "HIGH"
        elif len(heirs) > 1:
            result["risk_level"] = "MEDIUM"

        return result


# TEST
if __name__ == "__main__":
    builder = FamilyTreeBuilder()

    survey = "78/1"

    family = builder.load_demo_family(survey)
    result = builder.validate_heirs(family)

    print("\n🌳 Family Tree:\n", family)
    print("\n⚖️ Heir Validation:\n", result)