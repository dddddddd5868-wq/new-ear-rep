# Авторизация, роли и Google OAuth 2.0

    python -m venv venv && source venv/bin/activate   # Windows: venv\Scripts\activate
    pip install -r requirements.txt
    cp .env.example .env                              # Windows: copy .env.example .env
    python manage.py migrate
    python manage.py createsuperuser
    python manage.py test
    python manage.py runserver
