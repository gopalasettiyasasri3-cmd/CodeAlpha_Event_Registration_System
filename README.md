# Event Registration System (Django)

## Features
- Events list and event details
- User registration and login
- Register for events, see your registrations, and cancel active registrations
- Django admin for organizers to create/update events and manage registrations
- JSON REST API

## Setup (Windows)
1. Install Python 3.10+.
2. Extract this folder and open it in VS Code.
3. Open Terminal in this folder and run:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   ```
4. Initialize the database:
   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   ```
5. Start server:
   ```bash
   python manage.py runserver
   ```
6. Open http://127.0.0.1:8000/

## Admin
- Go to http://127.0.0.1:8000/admin/
- Sign in with the superuser created in step 4.
- Create events. Use a future date/time and set capacity.

## API endpoints
- `GET /api/events/` — list events
- `GET /api/events/<id>/` — event details
- `POST /api/events/<id>/register/` — register current authenticated user (session authentication)
- `GET /api/my-registrations/` — current user's registrations (login required)
- `POST /api/registrations/<id>/cancel/` — cancel own registration (login required)

Registration/cancel POSTs use Django REST Framework session authentication and require CSRF protection when used from a browser. The included web pages handle CSRF automatically.

## Notes
- Database defaults to SQLite for easy local setup. You can switch to PostgreSQL by configuring Django's DATABASES setting.
- This is a starter project for learning; for production deployment set a secure SECRET_KEY, DEBUG=False, allowed hosts, HTTPS, and use a production database.
