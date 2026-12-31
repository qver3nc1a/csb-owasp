# Overview
Simple ToDO web application built to include 5 security flaws from the OWASP top 10 list (2025) + csrf, as well as their fixes.

The implemented security flaws are:
- CSRF
- A01 (Broken Access Control)
- A04 (Cryptographic Failure)
- A05 (Injection)
- A07 (Authentication Failures)

The application is built with Django and each user has their own tasks.

# Installation instructions
Run the following commands:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install django
python manage.py migrate
python manage.py runserver