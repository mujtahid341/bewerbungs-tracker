# Bewerbungs-Tracker

A Django web app to keep track of Ausbildung applications in one place.

**Live demo:** https://mujtahid.pythonanywhere.com

![Dashboard with status counts and interview reminders](docs/dashboard.png)

## Why I built this

I am preparing to apply for an IT Ausbildung in Germany. With this project I want to show that I can work in a professional way, and prepare myself for bigger projects.

## Features

- Sign up, log in and log out
- Add, view, edit and delete applications
- Dashboard that counts applications by status (Applied, Interview, Offer, Rejected)
- Each user can only see and change their own applications
- Reminders for upcoming interviews
- Automated tests for login protection and data access

## Built with

- Python and Django
- SQLite
- Bootstrap
- PythonAnywhere (hosting)
- Git and GitHub with feature branches and pull requests

This is a learning project, built with AI assistance (Claude).

## Run locally

```bash
git clone https://github.com/mujtahid341/bewerbungs-tracker.git
cd bewerbungs-tracker
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env            # Windows: copy .env.example .env
python manage.py migrate
python manage.py runserver
```

Python 3.10 or newer is required. Set your own `SECRET_KEY` in `.env`, then open http://127.0.0.1:8000

## Run tests

```bash
python manage.py test
```

## Next steps

- German and English language support
- Reminders for deadlines
- CV and cover letter upload
- REST API

---

## Auf Deutsch

Der Bewerbungs-Tracker ist eine Web-App mit Django. Man kann seine Bewerbungen für eine Ausbildung speichern, bearbeiten und löschen. Ein Dashboard zeigt den Status.

Ich möchte mich für eine IT-Ausbildung in Deutschland bewerben. Mit diesem Projekt möchte ich zeigen, dass ich professionell arbeiten kann, und mich auf größere Projekte vorbereiten.
