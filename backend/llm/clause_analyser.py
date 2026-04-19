import json
import os

class ClauseAnalyser:

    def __init__(self):
        self.demo_mode = True
        self.demo_path = os.path.join(
            os.path.dirname(__file__),
            "../../data/demo_cases"
        )

    def analyze(self, extracted_data):
        if self.demo_mode:
            return self.load_demo_case(extracted_data)

        # Future: GPT / Claude integration
        return {
            "analysis": "LLM analysis placeholder",
            "risk_score": 50,
            "risk_label": "MEDIUM"
        }

    def load_demo_case(self, extracted_data):
        survey = extracted_data.get("survey_number")

        mapping = {
            "45/2": "case_01_clean.json",
            "78/1": "case_02_litigation.json",
            "22/5": "case_03_mortgage.json",
            "11/9": "case_04_heirship.json",
            "66/3": "case_05_undervaluation.json"
        }

        file_name = mapping.get(survey)

        if not file_name:
            return {
                "error": "No demo case found",
                "risk_score": 50,
                "risk_label": "UNKNOWN"
            }

        file_path = os.path.join(self.demo_path, file_name)

        with open(file_path, "r") as f:
            return json.load(f)


# TEST
if __name__ == "__main__":
    analyser = ClauseAnalyser()

    test_data = {
        "survey_number": "78/1"
    }

    result = analyser.analyze(test_data)

    print("\n📊 LLM Analysis Result:\n")
    print(json.dumps(result, indent=2))