# Vulnerable Flask XSS Lab

This is a simple Flask-based web application built for practicing and demonstrating **Cross-Site Scripting (XSS)** vulnerabilities.

## 🧪 Features

- `/` route: Insecure – reflects user input without sanitization
- `/safe` route: Secure – escapes user input before rendering
- Demonstrates basic OWASP Top 10 issue: XSS

## 🚀 How to Run

```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the app
python app.py
```

Visit: `http://127.0.0.1:5000/?comment=<script>alert(1)</script>`

## 🛡️ Disclaimer

This app is for **educational purposes only**. Do not deploy it to public servers without securing it first.
