# Member Portal

A Django project with registration, login, logout, and a login-protected home page.

## Run locally

```sh
python3 -m pip install -r requirements.txt
python3 manage.py migrate
python3 manage.py runserver
```

Open `http://127.0.0.1:8000/`. Register at `/register/`, log in at `/login/`, and log out using the button in the home-page navigation bar.

The project uses Django's built-in user model and password validators. Set `DJANGO_SECRET_KEY` and `DJANGO_DEBUG=false` when configuring it for deployment.
