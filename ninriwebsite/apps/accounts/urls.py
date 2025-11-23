

# accounts/urls.py
from django.urls import path, include
from . import views
from .views import CustomLoginView, logout_view



app_name = "accounts"

urlpatterns = [
    path("", include("django.contrib.auth.urls")),  
    path("login/", CustomLoginView.as_view(), name="login"),
    path("logout/", views.logout_view, name="logout"), 
    path("register/", views.register_view, name="register")

]
   


