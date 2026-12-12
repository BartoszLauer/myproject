from django.urls import path
from . import views

# podpięte w Lab0/urls.py pod "lab-4/"
app_name = "lab_4"

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("gallery/", views.gallery, name="gallery"),
    path("gallery/<int:pk>/", views.movie_detail, name="movie_detail"),
    path("api/movies/", views.api_movies, name="api_movies"),
]
