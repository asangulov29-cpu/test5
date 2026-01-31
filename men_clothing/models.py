from django.db import models
from django.db import models

class Clothing(models.Model):
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=100)
    size = models.CharField(max_length=10)
    price = models.DecimalField(max_digits=10, decimal_places=2)

# Ката чыкпашы үчүн ушул класстар болушу шарт:
class Shoes(models.Model):
    name = models.CharField(max_length=100)

class Pants(models.Model):
    name = models.CharField(max_length=100)

class Accessories(models.Model):
    name = models.CharField(max_length=100)

class Brand(models.Model):
    name = models.CharField(max_length=100)

class Review(models.Model):
    comment = models.TextField()

class Clothing(models.Model):
    name = models.CharField(max_length=200, verbose_name="Модель")
    category = models.CharField(max_length=100, verbose_name="Категория")
    size = models.CharField(max_length=10, verbose_name="Размер")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена")

    class Meta:
        verbose_name = "Предмет одежды"
        verbose_name_plural = "Одежда"

    def __str__(self):
        return f"{self.name} ({self.category})"

    class Shoes(models.Model):
        name = models.CharField(max_length=100)
        size = models.IntegerField()

    class Pants(models.Model):
        name = models.CharField(max_length=100)
        color = models.CharField(max_length=50)

    class Accessories(models.Model):
        name = models.CharField(max_length=100)

    class Brand(models.Model):
        name = models.CharField(max_length=100)

    class Review(models.Model):
        comment = models.TextField()