import json
import os


class EncumbranceScanner:

    def __init__(self):
        self.db_path = os.path.join(
            os.path.dirname(__file__),
            "../../data/mock_db/karnataka_properties.json"
        )

        with open(self.db_path, "r") as f:
            self.properties = json.load(f)

    def find_property(self, survey_number):
        for prop in self.properties:
            if prop["survey_number"] == survey_number:
                return prop
        return None

    def assess_encumbrance(self, property_data):
        if not property_data:
            return {
                "found": False,
                "risk_level": "UNKNOWN"
            }

        risk = {
            "found": True,
            "mortgage": property_data["mortgage"],
            "lender": property_data["lender"],
            "discharge": property_data["discharge"],
            "risk_level": "LOW"
        }

        if property_data["mortgage"] and not property_data["discharge"]:
            risk["risk_level"] = "HIGH"
        elif property_data["mortgage"]:
            risk["risk_level"] = "MEDIUM"

        return risk


# TEST
if __name__ == "__main__":
    scanner = EncumbranceScanner()

    survey = "78/1"

    prop = scanner.find_property(survey)
    result = scanner.assess_encumbrance(prop)

    print("\n🏠 Property Data:\n", prop)
    print("\n💰 Encumbrance Risk:\n", result)