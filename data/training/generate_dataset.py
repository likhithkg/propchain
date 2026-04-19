import pandas as pd
import random

rows = []

def generate_low():
    return {
        "ownership_clarity": 1,
        "num_owners": random.randint(1, 2),
        "has_will": 1,
        "family_disputes": 0,
        "pending_cases": 0,
        "injunction": 0,
        "encumbrance": 0,
        "mortgage_active": 0,
        "years_of_ownership": random.randint(10, 40),
        "property_value": random.randint(20, 200),
        "undervaluation_flag": 0,
        "missing_documents": 0,
        "legal_heir_issue": 0,
        "title_chain_break": 0,
        "court_history_count": 0,
        "risk_label": "LOW"
    }

def generate_medium():
    return {
        "ownership_clarity": random.randint(0, 1),
        "num_owners": random.randint(2, 4),
        "has_will": random.randint(0, 1),
        "family_disputes": random.randint(0, 1),
        "pending_cases": random.randint(0, 2),
        "injunction": 0,
        "encumbrance": random.randint(0, 1),
        "mortgage_active": random.randint(0, 1),
        "years_of_ownership": random.randint(5, 25),
        "property_value": random.randint(10, 150),
        "undervaluation_flag": random.randint(0, 1),
        "missing_documents": random.randint(0, 1),
        "legal_heir_issue": random.randint(0, 1),
        "title_chain_break": random.randint(0, 1),
        "court_history_count": random.randint(1, 3),
        "risk_label": "MEDIUM"
    }

def generate_high():
    return {
        "ownership_clarity": 0,
        "num_owners": random.randint(3, 6),
        "has_will": 0,
        "family_disputes": 1,
        "pending_cases": random.randint(2, 5),
        "injunction": random.randint(0, 1),
        "encumbrance": 1,
        "mortgage_active": 1,
        "years_of_ownership": random.randint(1, 15),
        "property_value": random.randint(5, 100),
        "undervaluation_flag": 1,
        "missing_documents": 1,
        "legal_heir_issue": 1,
        "title_chain_break": 1,
        "court_history_count": random.randint(3, 10),
        "risk_label": "HIGH"
    }

# Generate dataset
for _ in range(80):
    rows.append(generate_low())

for _ in range(60):
    rows.append(generate_medium())

for _ in range(60):
    rows.append(generate_high())

df = pd.DataFrame(rows)
df = df.sample(frac=1).reset_index(drop=True)

df.to_csv("risk_training_data.csv", index=False)

print("✅ Dataset created with realistic patterns!")