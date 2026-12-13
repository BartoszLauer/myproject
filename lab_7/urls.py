from django.urls import path
from . import views

# podpięte w Lab0/urls.py pod "lab-7/"
app_name = "lab_7"

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("gallery/", views.gallery, name="gallery"),
    path("gallery/<int:pk>/", views.movie_detail, name="movie_detail"),
    path("api/movies/", views.api_movies, name="api_movies"),
    path("api/movies/add/", views.api_add_movie, name="api_add_movie"),   # lab 7: POST + CSRF
    path("api/cors-test/", views.cors_test, name="cors_test"),            # lab 7: test CORS
]
