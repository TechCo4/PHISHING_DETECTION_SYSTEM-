#  Project: Automated Phishing Detection System
**Author:** [TechCo]  
**Academic Year:** 2026  
**Status:** Completed & Validated  

---

+───────────────────────+───────────────────────────────+───────────────+───────────────────────────────────+
| Threat Vector Domain  | Feature Extracted             | Metric Weight | Threat Risk Classification Range  |
+───────────────────────+───────────────────────────────+───────────────+───────────────────────────────────+
| URL Architecture      | - is_long_url (>60 chars)     | +2 Points     | Score = 0                         |
| Analysis              | - at_symbol_present (@)       | +3 Points     | 🟢 Safe / Whitelisted             |
|                       | - uses_ip_address (Raw IPv4)  | +4 Points     | (Clean, trusted domain)           |
|                       | - dot_count (>3 dots)         | +1 Point      |                                   |
|                       | - hyphen_count (>2 hyphens)   | +1 Point      | Score = 1 to 3                    |
|                       | - known_tunnels (Proxies)     | +6 Points     | 🟡 Suspicious / Monitor           |
|                       |                               | (Critical)    | (Displays mild anomalies)         |
|                       |                               |               |                                   |
|                       |                               |               | Score > 3                         |
|                       |                               |               | 🔴 Potential Phishing             |
|                       |                               |               | (High-severity breach)            |
+───────────────────────+───────────────────────────────+───────────────+───────────────────────────────────+

🟢 SAFE RECORDS: Legitimate production variables (e.g., Google, Wikipedia) where the heuristic risk score remains strictly 0.

🟡 SUSPICIOUS LOGS: Entries demonstrating structural anomalies or mild textual triggers, falling within a Score of 1–3.

🔴 POTENTIAL PHISHING: High-severity payload triggers (e.g., active reverse proxy links or masked database paths like paypal-login/verify.php) that breach safe thresholds

PHISHING_DETECTION_SYSTEM/
├── config/          # Centralized scoring and threshold settings
├── src/
│   ├── extractors/  # Raw textual & structural feature harvesting
│   ├── detectors/   # Weighted metric scoring and threat classification
│   └── utils/       # Auditing log pipelines and mathematical summaries
└── results/         # Persistent classification output tables