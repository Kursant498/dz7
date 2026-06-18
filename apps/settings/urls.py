from django.urls import path
from apps.settings import views

urlpatterns = [
    path("", views.home, name="home")
]