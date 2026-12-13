from django import forms

from .models import Movie


# lab 7: formularz do dodawania filmu (walidacja z modelu: rok 1888-2100, ocena 1-5)
class MovieForm(forms.ModelForm):
    class Meta:
        model = Movie
        fields = ["title", "genre", "year", "rating", "description", "watched"]
