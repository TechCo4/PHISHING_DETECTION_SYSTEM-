from src.extractors.feature_extractor import FeatureExtractor

class EmailDetector:
    def __init__(self):
        self.extractor = FeatureExtractor()

    def detect(self, email_body: str) -> dict:
        features = self.extractor.extract_email_features(email_body)
        risk_score = 0

        # Multi-Tier Scoring System
        risk_score += (features['high_risk_keywords'] * 3)
        risk_score += (features['med_risk_keywords'] * 1)
        if features['has_generic_greeting']: risk_score += 1
        if features['contains_html_links']: risk_score += 2

        # Mathematical Tier Distribution
        if risk_score == 0:
            classification = "Safe"
        elif 1 <= risk_score <= 2:
            classification = "Suspicious"       # Catching borderline spam
        else:
            classification = "Potential Phishing" # Catching malicious traps

        preview = email_body[:30].replace('\n', ' ') + "..."
        return {
            "email_preview": preview,
            "risk_score": int(risk_score),
            "classification": classification
        }