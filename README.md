# HeaderHawk

A lightweight HTTP security header analysis tool designed for security engineers, penetration testers, and developers to quickly evaluate web application security posture.

---

## Features

- Single target and batch scanning
- HTTP security header analysis
- Cookie security evaluation
- Risk scoring engine (0–100)
- Security grading system (A–F)
- HTML report generation
- CLI-based workflow

---

## Security Checks

HeaderHawk evaluates:

- Strict-Transport-Security (HSTS)
- Content-Security-Policy (CSP)
- X-Frame-Options
- X-Content-Type-Options
- Referrer-Policy
- Permissions-Policy
- Cookie security attributes (Secure, HttpOnly, SameSite)

---

## Installation

```bash
git clone https://github.com/muhammadtalha1322/HeaderHawk.git
cd HeaderHawk
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
