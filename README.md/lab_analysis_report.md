# Project: Automated Phishing Detection System
**Author:** [TechCo]  
**Academic Year:** 2026  
**Status:** Completed & Validated  

---

## 🔬 Heuristic Detection Metrics Matrix

The system extracts multi-vector structural and semantic features from incoming streams, computing localized threat scores based on assigned weights.

| Threat Vector Domain | Feature Extracted (Indicators) | Metric Weight | Threat Risk Classification Range |
| :--- | :--- | :--- | :--- |
| **URL Architecture Analysis** | 🔹 is_long_url (>60 chars)<br>🔹 at_symbol_present (@)<br>🔹 uses_ip_address (Raw IPv4)<br>🔹 dot_count (>3 dots)<br>🔹 hyphen_count (>2 hyphens)<br>🔹 known_tunnels (Proxies) | +2 Points<br>+3 Points<br>+4 Points<br>+1 Point<br>+1 Point<br>+6 Points *(Critical)* | **Score = 0**<br>🟢 **Safe / Whitelisted**<br>*Clean, trusted production domain.*<br><br>**Score = 1 to 3**<br>🟡 **Suspicious / Monitor**<br>*Displays mild anomalies; queue log.*<br><br>**Score > 3**<br>🔴 **Potential Phishing**<br>*High-severity threshold breached.* |
| **Email Text Analytics** | 🔹 high_risk_keywords (Urgent, Verify)<br>🔹 med_risk_keywords (Free, Bonus)<br>🔹 has_generic_greeting (Dear User)<br>🔹 contains_html_links (HTML Injection) | +3 Points/word<br>+1 Point/word<br>+1 Point<br>+2 Points | **Score = 0**<br>🟢 **Safe / Clean Mail**<br>*Standard corporate communication.*<br><br>**Score = 1 to 2**<br>🟡 **Suspicious Content**<br>*Isolate unverified sender text.*<br><br>**Score > 2**<br>🔴 **Potential Phishing**<br>*Aggressive semantic attack caught.* |

---

## 📊 Threat Analytics Zone Definitions

* **🟢 SAFE RECORDS:** Legitimate production variables (e.g., Google, Wikipedia) where the heuristic risk score remains strictly **0**.
* **🟡 SUSPICIOUS LOGS:** Entries demonstrating structural anomalies or mild textual triggers, falling within a score range of **1–3** for URLs or **1–2** for Emails.
* **🔴 POTENTIAL PHISHING:** High-severity payload triggers (e.g., active reverse proxy links or masked database paths like `paypal-login/verify.php`) that breach safe thresholds.

---

## 📂 Project Directory Layout

```text
PHISHING_DETECTION_SYSTEM/
│
├── config/              # Centralized configuration settings
│   └── config.json
│
├── data/                # Ingestion telemetry databases (Populated via Option 6)
│   ├── emails.csv
│   └── urls.csv
│
├── logs/                # Environment operational log channels
│   └── app.log
│
├── src/                 # Master engineering workspace
│   ├── detectors/       # Weighted scoring and threat classifiers
│   │   ├── email_detector.py
│   │   └── url_detector.py
│   ├── extractors/      # Structural and linguistic feature harvesters
│   │   └── feature_extractor.py
│   ├── utils/           # System utilities and log pipeline builders
│   └── main.py          # Master Suite Orchestrator Main Entrypoint
│
└── results/             # Persistent classification output data tables
    ├── email_results.csv
    └── url_results.csv