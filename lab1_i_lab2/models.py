from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Movie(models.Model):
    title = models.CharField("tytuł", max_length=200)
    description = models.TextField("opis")

    year = models.PositiveIntegerField(
        "rok premiery",
        validators=[MinValueValidator(1888), MaxValueValidator(2100)],
    )

    watched = models.BooleanField("obejrzany", default=True)

    genre = models.CharField("gatunek", max_length=50)

    rating = models.PositiveSmallIntegerField(
        "ocena (1-5)",
        validators=[MinValueValidator(1), MaxValueValidator(5)],
    )

    poster = models.CharField(
        "plakat",
        max_length=200,
        blank=True,
        help_text="np. lab1_i_lab2/posters/halloween.jpg",
    )

    class Meta:
        verbose_name = "film"
        verbose_name_plural = "filmy"

    def __str__(self):
        return f"{self.title} ({self.year})"

    @property
    def stars(self):
        return "★" * self.rating + "☆" * (5 - self.rating)
