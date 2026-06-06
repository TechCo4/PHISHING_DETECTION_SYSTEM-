import os
import csv
import json
import re
import sys
import time
import random
from urllib.parse import urlparse

# Real-time clipboard hook library
try:
    import pyperclip
except ImportError:
    pyperclip = None

# =====================================================================
# 🛠️ MODULE 1: FEATURE EXTRACTOR ENGINE
# =====================================================================
class InternalFeatureExtractor:
    def __init__(self):
        self.email_high_risk = ["urgent", "suspended", "verify", "password", "security", "alert", "login", "action required", "bank"]
        self.email_med_risk = ["free", "money", "winner", "bonus", "formula", "deal", "cheap", "click here"]
        self.url_high_risk = ["login", "verify", "verification", "secure", "account", "webscr", "signin", "auth", "credential"]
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

# =====================================================================
# 🔬 MODULE 2: HEURISTIC DETECTORS (Advanced Range Matching)
# =====================================================================
class InternalURLDetector:
    def __init__(self, extractor):
        self.extractor = extractor
        self.known_tunnels = ["loclx.io", "ngrok-free.app", "trycloudflare.com", "localhost.run", "pagekite.me"]

    def detect(self, url: str) -> dict:
        features = self.extractor.extract_url_features(url)
        risk_score = 0
        try:
            normalized = url if re.match(r'^https?://', url, re.IGNORECASE) else "http://" + url
            domain = urlparse(normalized).netloc.lower().split(':')[0]
        except Exception:
            domain = url

        if features['is_long_url']: risk_score += 2
        if features['at_symbol_present']: risk_score += 3
        if features['uses_ip_address']: risk_score += 4
        if features['dot_count'] > 3: risk_score += 1
        if features['hyphen_count'] > 2: risk_score += 1
        risk_score += (features['high_risk_keywords'] * 3)
        risk_score += (features['med_risk_keywords'] * 1)

        for tunnel in self.known_tunnels:
            if tunnel in domain:
                risk_score += 6
                break

        if risk_score == 0: classification = "Safe"
        elif 1 <= risk_score <= 3: classification = "Suspicious"
        else: classification = "Potential Phishing"

        return {"url": url, "risk_score": int(risk_score), "classification": classification}

class InternalEmailDetector:
    def __init__(self, extractor):
        self.extractor = extractor

    def detect(self, email_body: str) -> dict:
        features = self.extractor.extract_email_features(email_body)
        risk_score = 0
        risk_score += (features['high_risk_keywords'] * 3)
        risk_score += (features['med_risk_keywords'] * 1)
        if features['has_generic_greeting']: risk_score += 1
        if features['contains_html_links']: risk_score += 2

        if risk_score == 0: classification = "Safe"
        elif 1 <= risk_score <= 2: classification = "Suspicious"
        else: classification = "Potential Phishing"

        preview = email_body[:40].replace('\n', ' ') + "..."
        return {"email_preview": preview, "risk_score": int(risk_score), "classification": classification}

# =====================================================================
# 🎛️ MODULE 3: MAIN ORCHESTRATOR SYSTEM (The All-in-One Dashboard)
# =====================================================================
class PhishingDetectionSystem:
    def __init__(self):
        self.extractor = InternalFeatureExtractor()
        self.url_detector = InternalURLDetector(self.extractor)
        self.email_detector = InternalEmailDetector(self.extractor)
        self.paths = {
            "raw_url_data": "data/urls.csv", "raw_email_data": "data/emails.csv",
            "url_results": "results/url_results.csv", "email_results": "results/email_results.csv"
        }
        os.makedirs("data", exist_ok=True)
        os.makedirs("results", exist_ok=True)

    def generate_thousands_of_test_records(self, count=999):
        print(f"\n[*] Generating {count} balanced testing records locally...")
        safe_domains = ["google.com", "wikipedia.org", "github.com"]
        phish_domains = ["secure-login-update", "verify-bank-alert", "paypal-support"]
        
        with open(self.paths['raw_url_data'], 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['url'])
            for i in range(count):
                if i % 3 == 0: writer.writerow([f"https://www.{random.choice(safe_domains)}/about"])
                elif i % 3 == 1: writer.writerow([f"http://{random.choice(safe_domains)}/account-update-{i}"])
                else: writer.writerow([f"http://192.168.1.1/{random.choice(phish_domains)}/login.php"])

        with open(self.paths['raw_email_data'], 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['email_body'])
            for i in range(count):
                if i % 3 == 0: writer.writerow([f"Meeting schedule confirmation {i}."])
                elif i % 3 == 1: writer.writerow([f"Get the cheap product bonus formula deal!"])
                else: writer.writerow([f"URGENT: Your account is suspended. Verify password!"])

        print(f"[+] Balanced dataset successfully loaded into data/ folder.")
        input("\nPress Enter to return to menu...")

    def show_custom_report(self, title, results):
        total = len(results)
        safe = sum(1 for r in results if r['classification'] == 'Safe')
        suspicious = sum(1 for r in results if r['classification'] == 'Suspicious')
        phish = sum(1 for r in results if r['classification'] == 'Potential Phishing')
        print("\n" + "█"*60 + f"\n       📊 {title.upper()} SUMMARY REPORT\n" + "█"*60)
        print(f" 🟢 SAFE RECORDS         : {safe}  ({(safe/total)*100:.1f}%)")
        print(f" 🟡 SUSPICIOUS LOGS      : {suspicious}  ({(suspicious/total)*100:.1f}%)")
        print(f" 🔴 POTENTIAL PHISHING   : {phish}  ({(phish/total)*100:.1f}%)")
        print("─"*60 + f"\n 🎯 TOTAL PROCESSED CORES: {total}\n" + "█"*60)

    def process_urls(self):
        input_path = self.paths['raw_url_data']
        if not os.path.exists(input_path) or os.stat(input_path).st_size == 0:
            print("\n[-] Error: URL CSV empty. Run Option 7 first!"); input(); return
        results = []
        with open(input_path, 'r', encoding='utf-8') as infile:
            reader = csv.reader(infile); next(reader, None)
            for row in reader:
                if row: results.append(self.url_detector.detect(row[0].strip()))
        self.show_custom_report("URL Batch Analysis", results)
        input("\nPress Enter to return to menu...")

    def process_emails(self):
        input_path = self.paths['raw_email_data']
        if not os.path.exists(input_path) or os.stat(input_path).st_size == 0:
            print("\n[-] Error: Email CSV empty. Run Option 7 first!"); input(); return
        results = []
        with open(input_path, 'r', encoding='utf-8') as infile:
            reader = csv.reader(infile); next(reader, None)
            for row in reader:
                if row: results.append(self.email_detector.detect(row[0].strip()))
        self.show_custom_report("Email Batch Analysis", results)
        input("\nPress Enter to return to menu...")

    def live_url_test(self):
        print("\n---  REAL-TIME URL MANUAL SCANNED MODE ---")
        user_url = input("Paste or type the URL to analyze manually: ").strip()
        if user_url:
            res = self.url_detector.detect(user_url)
            print("\n" + "═"*50)
            print(f"  TARGET URL   : {res['url']}")
            print(f"  RISK SCORE   : {res['risk_score']}")
            print(f"  SYSTEM VERDICT: {res['classification']}")
            print("═"*50)
        input("\nPress Enter to return to menu...")

    def live_email_test(self):
        print("\n---  REAL-TIME EMAIL MANUAL SCANNED MODE ---")
        user_email = input("Type or paste short email content text: ").strip()
        if user_email:
            res = self.email_detector.detect(user_email)
            print("\n" + "═"*50)
            print(f"  CONTENT PREVIEW: {res['email_preview']}")
            print(f"  RISK SCORE     : {res['risk_score']}")
            print(f"  SYSTEM VERDICT  : {res['classification']}")
            print("═"*50)
        input("\nPress Enter to return to menu...")

    def start_live_agent_hook(self):
        if not pyperclip:
            print("[-] Error: pyperclip library missing. Run 'pip install pyperclip' first.")
            input(); return


        print("     PHISHGUARD LIVE DEPLOYMENT ACTIVE (BACKGROUND INTERCEPTOR)")
        print("     MONITORING BROWSERS & EMAILS VIA LIVE ENDPOINT TELEMETRY")
        print("     INSTRUCTION: Minimize window, go to browser/email and COPY any text.")
        print("     PRESS [CTRL + C] INSIDE THIS TERMINAL TO STOP AGENT.")
      

        last_scanned_text = ""
        try:
            while True:
                current_clipboard = pyperclip.paste().strip()
                if current_clipboard and current_clipboard != last_scanned_text:
                    last_scanned_text = current_clipboard
                    
                    if re.match(r'^https?://', current_clipboard, re.IGNORECASE) or "." in current_clipboard.split('/')[0]:
                        print(f"📡 [BROWSER INTERCEPT] Active navigation trace caught...")
                        res = self.url_detector.detect(current_clipboard)
                        print(f"➡ [{res['classification'].upper()}] URL: {res['url']} (Score: {res['risk_score']}/10)\n" + "─"*50)
                    else:
                        print(f"📥 [EMAIL INTERCEPT] Incoming text stream communication caught...")
                        res = self.email_detector.detect(current_clipboard)
                        print(f"➡ [{res['classification'].upper()}] Email: {res['email_preview']} (Score: {res['risk_score']}/10)\n" + "─"*50)
                time.sleep(1)
        except KeyboardInterrupt:
            print("\n[-] Disengaging Live Background Telemetry Agent.")
            input("\nPress Enter to return to menu...")

    def run_menu(self):
        while True:
            print("\n=====  PHISHING_DETECTION =====")
            print("  1. Analyze Batch URLs from CSV Logs")
            print("  2. Analyze Batch Emails from CSV Logs")
            print("  3. Scan a Custom URL String (Manual Input Test)")
            print("  4. Scan a Custom Email Text (Manual Input Test)")
            print("  5. START LIVE BACKGROUND AGENT (Browser & Mail Interceptor)")
            print("  6. Auto-Generate Balanced CSV Testing Records")
            print("  7. Exit Security Engine")
            print("======================================================")
            
            choice = input("\nEnter execution choice [1-7]: ").strip()
            if choice == '1': self.process_urls()
            elif choice == '2': self.process_emails()
            elif choice == '3': self.live_url_test()
            elif choice == '4': self.live_email_test()
            elif choice == '5': self.start_live_agent_hook()
            elif choice == '6': self.generate_thousands_of_test_records()
            elif choice == '7': 
                print("\n[-] Shutting down Orchestrator. Systems Clean. Goodbye.")
                break

if __name__ == "__main__":
    system = PhishingDetectionSystem()
    system.run_menu()