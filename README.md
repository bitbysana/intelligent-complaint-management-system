# Intelligent Complaint Management System

ICMS is a Django application for sending public complaints to local departments and following them until they are solved. Citizens, departments, district officers, provincial officers and admins each have their own login and dashboard.

## Features

- Separate signup, login and dashboard for users, departments, district officers and provincial officers, plus a staff login for admins
- Two-step complaint form: details with a photo, then a choice of the departments registered for that location
- Department inbox where officers answer complaints with a message and an optional image
- Confirmation by the user, which marks a complaint as solved
- Search, status filters and pagination on complaint lists
- Dashboards with counts and charts from the database: monthly trend, status, type, priority, department and district
- Posts that users publish and admins review
- Light and dark mode, responsive on phones
- JSON API for accounts, JWT tokens and password reset, with Swagger and ReDoc pages

The user picks the department by hand from a list that is filtered by location.

## Roles

| Role               | Login                | Can see                                            |
| ------------------ | -------------------- | -------------------------------------------------- |
| User               | `/login/user/`       | Own complaints and posts                           |
| Department         | `/login/department/` | Complaints sent to the department                  |
| District officer   | `/login/district/`   | Departments and figures of the district            |
| Provincial officer | `/login/provencial/` | District offices and figures of the province       |
| Admin              | `/login/admin/`      | All figures, all posts and the Django admin        |

## Complaint status

| Status              | Meaning                                       |
| ------------------- | --------------------------------------------- |
| Awaiting department | Saved, but no department has been chosen yet  |
| Pending             | Sent to a department, no response yet         |
| Responded           | Answered, waiting for the user to agree       |
| Solved              | The user agreed to the response               |

## Stack

- Python 3.12, Django 5, SQLite
- Django REST Framework, Simple JWT, drf-spectacular
- Tailwind CSS 4, Alpine.js and Chart.js for the application pages
- SCSS (django-sass-processor) and Bootstrap for the public home page

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000/. Set your own values for `DJANGO_SECRET_KEY` and `SIGNING_KEY` in `.env`.

In development, emails are written to the `emails/` folder.

## Styles

The compiled stylesheet `static/assets/css/app.css` is part of the repository, so Node.js is only needed to change it:

```bash
cd frontend
npm install
npm run build
```

## Tests

```bash
python manage.py test
```

## Production

Set `DJANGO_SETTINGS_MODULE=config.settings.production`, then build the static files and let your web server serve `staticfiles/` and `media/`:

```bash
python manage.py collectstatic
python manage.py compilescss --use-storage
gunicorn config.wsgi
```

## Structure

```
apps/
  complains/       complaints, departments, officers and dashboards
    forms/         signup, login, complaint, response and profile forms
    managers/      complaint queries and status rules
    services/      complaint workflow and analytics
    utils/         roles, access checks and list helpers
    tests/         role, access and workflow tests
    urls/ views/   one module for each role
  core/            user model and account API
  home/            public home page
  notifications/   email records and the email service
config/            settings, JWT authentication, API responses
frontend/          Tailwind source
shared/enums/      shared enumerations
static/assets/     compiled styles, scripts, images and videos
templates/         public pages, layouts, components and role pages
```
