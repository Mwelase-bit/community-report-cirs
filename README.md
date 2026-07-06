# CIRS — Community Issue Reporting System

A Django web application for reporting and tracking community issues, built for the NHCI63110 (Human-Computer Interaction) course.

## Apps

- **`reports`** — issue reporting: create, view, and track community issues
- **`users`** — user accounts and authentication

## Tech Stack

- Python / Django
- Django templates (`templates/`)

## Running Locally

```bash
git clone https://github.com/Mwelase-bit/community-report-cirs.git
cd community-report-cirs
python -m venv venv
source venv/bin/activate  # venv\Scripts\activate on Windows

pip install django

python manage.py migrate
python manage.py runserver
```

Then open `http://localhost:8000` in your browser.
