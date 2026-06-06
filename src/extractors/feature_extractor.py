import re

class FeatureExtractor:
    def __init__(self):
        # Critical Phishing Indicators
        self.email_high_risk = ["urgent", "suspended", "verify", "password", "security", "alert", "login", "action required"]
        # Mild Spam Indicators (Jo aapke dataset mein hain)
        self.email_med_risk = ["free", "money", "winner", "bonus", "formula", "product", "growth", "pill", "viagra", "deal", "cheap"]
        
        # URL Threats
        self.url_high_risk = ["login", "verify", "verification", "secure", "account", "webscr", "cgi-bin", "signin", "auth", "credential"]
        self.url_med_risk = ["update", "banking", "paypal", "skype", "cmd=", "wallet", "free", "bonus"]

    def extract_url_features(self, url: str) -> dict:
        url_lower = url.lower()
        features = {
            'is_long_url': len(url) > 60,
            'at_symbol_present': '@' in url,
            'uses_ip_address': bool(re.search(r'(?:^|://)(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})', url)),
            'dot_count': url.count('.'),
            'hyphen_count': url.count('-'),
            'high_risk_keywords': sum(url_lower.count(kw) for kw in self.url_high_risk),
            'med_risk_keywords': sum(url_lower.count(kw) for kw in self.url_med_risk)
        }
        domain_part = url.split('/')[2] if '://' in url else url.split('/')[0]
        features['subdomain_count'] = max(0, domain_part.count('.') - 1)
        return features

    def extract_email_features(self, email_body: str) -> dict:
        body_lower = email_body.lower()
        features = {
            'high_risk_keywords': sum(body_lower.count(word) for word in self.email_high_risk),
            'med_risk_keywords': sum(body_lower.count(word) for word in self.email_med_risk),
            'has_generic_greeting': any(g in body_lower for g in ["dear customer", "dear user", "dear friend"]),
            'contains_html_links': bool(re.search(r'<a\s+href|=http', body_lower))
        }
        return features