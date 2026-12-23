# Student Registration System (Django)

A Django project implementing the requested student registration form and database table.

## Features
- Student registration form with server-side validation and clear field errors.
- Full name: Unicode letters and spaces only (supports Arabic and English).
- University ID: exactly 9 digits, starts with 1 or 2, unique in the database.
- ID Number: exactly 9 digits, starts with 9, 8, or 4.
- Mobile: exactly 10 digits, starts with 059 or 056.
- Address: maximum 150 characters.
- Date of Birth: date input.
- Image: JPG/PNG only (Django ImageField; Pillow verifies image content).
- Responsive table with all requested columns and an Add New Student button.
- SQLite database and Django admin registration.

## Requirements
- Python 3.10+
- pip

## Run on Windows
```bash
py -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
py manage.py migrate
py manage.py runserver
```

## Run on macOS / Linux
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/ and choose **Add New Student**.
The Django admin is available at http://127.0.0.1:8000/admin/ (create an admin account with `python manage.py createsuperuser`).

## GitHub submission
Create an empty GitHub repository, then from this project folder run:
```bash
git init
git add .
git commit -m "Complete Django student registration project"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```
Replace the remote URL with your own repository URL.

## Screenshots for submission
Run the project locally, add a sample student, then capture:
1. The registration page with its fields visible.
2. The student list showing the saved record and image.
Screenshots should be genuine captures from your running project; no fabricated evidence is included in this ZIP.


## Important URL fix
The main URL configuration (`student_portal/urls.py`) registers both routes directly:
- `/` — student table
- `/add/` — add student form

If Django still shows only `admin/`, a route named `home`, and `media/`, the server is running a different/older project folder. Stop it with Ctrl+C, extract this corrected ZIP into a new folder, open a terminal in the folder that contains `manage.py`, and run:
```bash
python manage.py runserver
```
Do not run `runserver` from the old starter-project folder.
