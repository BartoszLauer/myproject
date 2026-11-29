from django.urls import path
from . import views

# podpięte w Lab0/urls.py pod "lab1-i-lab2/"
app_name = "lab1_i_lab2"

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("gallery/", views.gallery, name="gallery"),
    path("gallery/<int:pk>/", views.movie_detail, name="movie_detail"),
]
