import spacy
from rapidfuzz import fuzz
from transformers import AutoTokenizer, AutoModelForTokenClassification, pipeline

# Load spaCy model
nlp = spacy.load("en_core_web_sm")

# Load LegalBERT (NER)
tokenizer = AutoTokenizer.from_pretrained("nlpaueb/legal-bert-base-uncased")
model = AutoModelForTokenClassification.from_pretrained("nlpaueb/legal-bert-base-uncased")

ner_pipeline = pipeline("ner", model=model, tokenizer=tokenizer, aggregation_strategy="simple")


class NLPProcessor:

    def split_clauses(self, text):
        doc = nlp(text)
        return [
    sent.text.strip()
    for sent in doc.sents
    if len(sent.text.strip()) > 5
]

    def extract_entities(self, text):
        # limit to 512 tokens for model safety
        return ner_pipeline(text[:512])

    def detect_risk_clauses(self, clauses):
        risk_flags = {
            "ownership_issue": False,
            "dispute": False,
            "mortgage": False,
            "injunction": False
        }

        for clause in clauses:
            c = clause.lower()

            if fuzz.partial_ratio("ownership unclear", c) > 80:
                risk_flags["ownership_issue"] = True

            if fuzz.partial_ratio("dispute", c) > 80:
                risk_flags["dispute"] = True

            if fuzz.partial_ratio("mortgage", c) > 80:
                risk_flags["mortgage"] = True

            if fuzz.partial_ratio("injunction", c) > 80:
                risk_flags["injunction"] = True

        return risk_flags


# 🔥 TEST
if __name__ == "__main__":
    sample_text = """
    Owner: Suresh B. There is a pending dispute regarding ownership.
    The property is under mortgage with SBI. Court has issued an injunction.
    """

    processor = NLPProcessor()

    clauses = processor.split_clauses(sample_text)
    entities = processor.extract_entities(sample_text)
    risks = processor.detect_risk_clauses(clauses)

    print("\n📄 Clauses:\n", clauses)
    print("\n🧠 Entities:\n", entities)
    print("\n⚠️ Risk Flags:\n", risks)