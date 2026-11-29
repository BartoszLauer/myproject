from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Movie(models.Model):
    title = models.CharField("tytuł", max_length=200)
    description = models.TextField("opis")

    # sam rok wystarczy, DateField byłby na wyrost
    year = models.PositiveIntegerField(
        "rok premiery",
        validators=[MinValueValidator(1888), MaxValueValidator(2100)],
    )

    # False = jeszcze do obejrzenia (przyda się do filtra w galerii)
    watched = models.BooleanField("obejrzany", default=True)

    genre = models.CharField("gatunek", max_length=50)

    # 1-5, tyle ile gwiazdek w galerii
    rating = models.PositiveSmallIntegerField(
        "ocena (1-5)",
        validators=[MinValueValidator(1), MaxValueValidator(5)],
    )

    # ścieżka do pliku w static, nie ImageField (nie trzeba Pillow ani media)
    poster = models.CharField(
        "plakat",
        max_length=200,
        blank=True,
        help_text="np. lab1_i_lab2/posters/halloween.jpg",
    )

    class Meta:
        verbose_name = "film"
        verbose_name_plural = "filmy"

    # to widać w adminie zamiast "Movie object (1)"
    def __str__(self):
        return f"{self.title} ({self.year})"

    # gwiazdki liczone tu, w szablonie tylko {{ movie.stars }}
    @property
    def stars(self):
        return "★" * self.rating + "☆" * (5 - self.rating)
