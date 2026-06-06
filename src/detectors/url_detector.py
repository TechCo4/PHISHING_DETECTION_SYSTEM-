import socket
import re
from urllib.parse import urlparse
from src.extractors.feature_extractor import FeatureExtractor

class URLDetector:
    def __init__(self):
        self.extractor = FeatureExtractor()
        # High-grade tunnel signatures from PhishGuard
        self.known_tunnels = [
            "loclx.io", "ngrok-free.app", "trycloudflare.com", "localhost.run", 
            "pagekite.me", "telebit.io", "serveo.net", "ngrok.io", "localtunnel.me"
        ]

    def live_dns_intel(self, domain: str) -> tuple:
        """PhishGuard's Live Network Layer Query inside CSV Engine"""
        try:
            resolved_ip = socket.gethostbyname(domain)
            try:
                host_info = socket.gethostbyaddr(resolved_ip)[0].lower()
            except Exception:
                host_info = "unknown"
            return resolved_ip, host_info
        except Exception:
            return None, None

    def detect(self, url: str) -> dict:
        features = self.extractor.extract_url_features(url)
        risk_score = 0
        
        # URL Parsing
        try:
            if not re.match(r'^https?://', url, re.IGNORECASE):
                normalized_url = "http://" + url
            else:
                normalized_url = url
            parsed = urlparse(normalized_url)
            domain = parsed.netloc.lower().split(':')[0]
        except Exception:
            domain = url

        # LAYER 1: Text Heuristics (Pehle wale project ki logic)
        if features['is_long_url']: risk_score += 15
        if features['at_symbol_present']: risk_score += 25
        if features['uses_ip_address']: risk_score += 35
        risk_score += (features['high_risk_keywords'] * 20)

        # LAYER 2: Live Proxy/Tunnel Check (PhishGuard Logic)
        for tunnel in self.known_tunnels:
            if tunnel in domain:
                risk_score += 60
                break

        # LAYER 3: Live Network Socket Interrogation (PhishGuard Logic)
        resolved_ip, host_provider = self.live_dns_intel(domain)
        if resolved_ip:
            if resolved_ip.startswith("127.") or resolved_ip == "0.0.0.0":
                risk_score += 50
            if any(k in host_provider for k in ['ngrok', 'cloudflare', 'localxpose', 'tunnel']):
                risk_score += 40
        else:
            # Active dead-link flag
            risk_score += 15

        # Final Accurate Classification
        final_score = min(risk_score, 100)
        
        # Ab aapka data 30, 40, 60 har range mein divide hoga!
        if final_score <= 15:
            classification = "Safe"
        elif 16 <= final_score <= 45:
            classification = "Suspicious"
        else:
            classification = "Potential Phishing"

        return {
            "url": url,
            "risk_score": int(final_score),
            "classification": classification
        }