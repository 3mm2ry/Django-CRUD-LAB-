
from django.db import models
from django.contrib.auth.models import User


class Book(models.Model):
    title = models.CharField(max_length=100)
    author = models.CharField(max_length=80)
    description = models.TextField()
    published_year = models.IntegerField()
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True)

    class Meta:
        db_table = 'books'
        ordering = ['title']


class Review(models.Model):
    book = models.ForeignKey(
        Book,
        on_delete=models.CASCADE,
        related_name='reviews'
    )
    reviewer_name = models.CharField(max_length=80)
    rating = models.IntegerField()
    comment = models.TextField()

    class Meta:
        db_table = 'reviews'
