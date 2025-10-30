from django.db import models
from users.models import MainUser


class Book(models.Model):

    GENRE_TYPES = (
        ("ACT", "ACTION",),
        ("RMC", "ROMANCE",),
        ("SCN", "SCIENCE",),
    )

    name = models.CharField(max_length=100)
    pages = models.IntegerField()
    price = models.FloatField()
    author = models.ForeignKey(MainUser, on_delete=models.CASCADE)
    genre = models.CharField(max_length=3, choices=GENRE_TYPES)
    score = models.DecimalField(max_digits=5, decimal_places=2)
