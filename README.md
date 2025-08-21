# Online Job Portal (Django)

A minimal, clean Django job portal with two roles:
- **Employer**: post and manage jobs.
- **Candidate**: browse and apply for jobs.

## Features
- Signup/login with role selection (Employer/Candidate)
- Employers can create/edit job postings
- Candidates can apply once per job (duplicate applications are prevented)
- Job search by keyword/location
- Admin panel for full control

## Requirements
- Python 3.9+
- Django 4.2+

## Quick Start

```bash
python -m venv venv
source venv/bin/activate  # on Windows: venv\Scripts\activate
pip install -r requirements.txt

python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser  # create admin login
python manage.py runserver
```

Open: http://127.0.0.1:8000/

### Create data
- Sign up as **Employer** to post a job at `/jobs/create/`
- Sign up as **Candidate** to apply to jobs

## Notes
- Default DB is SQLite (`db.sqlite3`). Change in `jobportal/settings.py` if needed.
- `DEBUG=True` for development.