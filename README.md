# SkillNest 🎓

A mini product platform for discovering short courses and workshops.

## Live URLs
- App: https://skillnest-o9xw.onrender.com

## Tech Stack
- Backend: Python, Django, Django REST Framework
- Auth: JWT (SimpleJWT) with token blacklisting
- Frontend: HTML, CSS, JavaScript
- Database: PostgreSQL (production), SQLite (development)
- Deployment: Render

## Features
- User registration and login with JWT
- Strong password validation
- Account lockout after 5 failed attempts
- Single session enforcement
- Admin CRUD for courses
- Course enrollment system
- User dashboard

## Security Features
- JWT authentication
- Token blacklisting on logout
- Account lockout (15 mins after 5 failed attempts)
- Single active session per account
- Password strength validation


pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
