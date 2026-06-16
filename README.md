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
git clone https://github.com/YOUR_USERNAME/HeaderHawk.git
cd HeaderHawk
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
````

---

## Usage

### Single Target Scan

```bash
python headerhawk.py -u example.com
```

### Batch Scan

```bash
python headerhawk.py -f domains.txt
```

---

## Output

* Console security report
* Risk score (0–100)
* Security grade (A–F)
* HTML report saved locally

---

## Project Structure

```
HeaderHawk/
├── analyzer/
├── reports/
├── utils/
├── headerhawk.py
├── requirements.txt
└── README.md
```

---

## Example Output

```
Target: https://example.com
Score: 75/100
Grade: C
Issues:
- Missing CSP
- Missing HSTS
- Missing X-Frame-Options
```

---


## Disclaimer

This tool is for educational and authorized security testing only. Unauthorized scanning of systems without permission is strictly prohibited.

---

## Author

Security Research Project by Muhammad Talha
