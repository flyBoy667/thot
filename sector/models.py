from django.db import models


# Create your models here.

class Sector(models.Model):
    name = models.CharField(max_length=125, db_index=True, unique=True)
    description = models.TextField(max_length=500)
    amount_of_training = models.FloatField()

    def __str__(self):
        return self.name
