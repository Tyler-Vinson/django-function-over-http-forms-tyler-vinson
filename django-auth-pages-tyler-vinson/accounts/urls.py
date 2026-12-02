from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path

from . import views
from .forms import StyledAuthenticationForm


urlpatterns = [
    path("", views.home, name="home"),
    path(
        "login/",
        LoginView.as_view(
            template_name="accounts/login.html",
            authentication_form=StyledAuthenticationForm,
            redirect_authenticated_user=True,
        ),
        name="login",
    ),
    path(
        "logout/",
        LogoutView.as_view(template_name="accounts/logged_out.html"),
        name="logged_out",
    ),
    path("register/", views.register, name="register"),
]
