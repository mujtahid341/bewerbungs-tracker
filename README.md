# Bewerbungs-Tracker

A Django web app to keep track of Ausbildung applications.

**Status:** in development (step 1: project setup)

## Run locally

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env            # Windows: copy .env.example .env
python manage.py migrate
python manage.py runserver
```

Then open http://127.0.0.1:8000

Before starting, set your own `SECRET_KEY` in `.env`.

## Run tests

```bash
python manage.py test
```
