# Enterprise Security Directive: Spotting and Preventing Phishing Attacks
 *Prepared by: TechCo*
  *Year: 2026*

---

## 1. Why User Awareness Matters
Even the most advanced automated security filters cannot catch 100% of malicious emails. Cyberattackers constantly exploit human psychology—fear, curiosity, and urgency—to bypass technical defenses. This guide provides quick, actionable rules based on our laboratory's automated detection logic to help you identify threat vectors instantly.

---

## 2. Anatomy of a Phishing Attack: The Red Flags

Our detection models analyze two critical components of an attack. Here is what you must look for manually:

### A. The Email Body (Linguistic Traps)
* **Urgency & Panic:** Phrases like *"Account Suspended,"* *"Immediate Verification Required,"* or *"Security Breach Alert"* are designed to make you act without thinking.
* **Generic Greetings:** Legitimate organizations address you by your real name. Be highly suspicious of emails starting with *"Dear Customer,"* *"Dear User,"* or *"Dear Account Holder."*
* **Deceptive Links:** Buttons or text that say *"Click Here to Login"* but hide the real destination.

### B. The URL (Structural Traps)
Before you click any link or enter your password, hover your mouse over the URL and inspect its structure:
* **IP Addresses:** Real companies do not use raw numbers like `http://192.168.1.45/login.html` for their public login pages.
* **Subdomain Stacking:** Watch out for lookalike domains trying to mimic popular services, such as `www.paypal.com.secure-update-login.net`.
* **Typosquatting (Character Substitution):** Slight misspellings designed to trick the eye, like `micros0ft.com` (using a zero) instead of `microsoft.com`.

---

## 3. The Interactive Threat Assessment Checklist

Use this quick standard checklist before interacting with any external communication:

| Question to Ask Yourself | Safe Indicator | Phishing Indicator |
| :--- | :---: | :---: |
| Is the sender address verified and expected? | Yes | No (Looks strange or spoofed) |
| Is there an aggressive deadline or threat? | No | Yes ("Within 24 hours") |
| Does the link match the official company domain? | Yes | No (Mismatched or complex domain) |
| Does the email ask for your password or OTP? | Never | Yes |

---

## 4. Operational Incident Response Protocol

If you encounter an email that triggers any of our detection system's parameters, enforce the following blueprint immediately:

```text
[SUSPICIOUS EMAIL INBOX]
         │
         ├──► 1. DO NOT click any embedded hyperlinks.
         ├──► 2. DO NOT download or execute attached files.
         └──► 3. Forward the raw message to: security-alert@yourdomain.edu