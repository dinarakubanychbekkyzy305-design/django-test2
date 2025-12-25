from django.db import models

from django.db import models

class Car(models.Model):
    brand = models.CharField(max_length=55)
    model = models.CharField(max_length=55)
    price = models.IntegerField()
    year = models.CharField(max_length=100)

    def __str__(self):
        return self.brand


class Motorcycle(models.Model):
    brand = models.CharField(max_length=55)
    model = models.CharField(max_length=55)
    price = models.IntegerField()
    year = models.IntegerField(max_length=100)


    def __str__(self):
        return self.brand