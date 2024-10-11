from django.db import models
from django.contrib.auth.models import AbstractUser


# Create your models here.

class User(AbstractUser):
    profile_photo = models.ImageField(verbose_name="Photo de profile", null=True, blank=True)
    tel = models.CharField(max_length=12, verbose_name="Numéro de telephone")

    STUDENT = 'STUDENT'
    PROFESSOR = 'PROFESSOR'

    ROLE_CHOICES = (
        (STUDENT, 'Etudiant'),
        (PROFESSOR, 'Professeur'),
    )

    role = models.CharField(choices=ROLE_CHOICES, max_length=20, verbose_name='Rôle', null=True)

    def __str__(self):
        return self.first_name + ' ' + self.last_name


class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, primary_key=True)


class Professor(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, primary_key=True)
