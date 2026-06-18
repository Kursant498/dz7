from django.db import models

# Create your models here.
class BookInfo(models.Model):
    title = models.CharField(
        max_length=50,
        verbose_name="Название"
    )

    price = models.IntegerField(
        verbose_name="Цена"
    )

    author = models.CharField(
        max_length=60,
        verbose_name="Писатель"
    )

    is_available = models.BooleanField(default=True, verbose_name="В наличии")

    def __str__(self):
        return self.title

