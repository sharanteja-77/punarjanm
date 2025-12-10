from xml.etree.ElementInclude import include
from django.urls import path
from ..api.views import test_api
from . import views
from django.urls import path, include



urlpatterns = [
    path("signup", views.signup, name="signup"),
    path("login", views.login, name="login"),
    path("home", views.home, name="home"),
    path("", include("yourapp.urls")),
    path("test/", test_api),
    path("api/", include("api.urls")),
]
