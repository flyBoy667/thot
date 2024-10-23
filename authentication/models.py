from django.db import models
from django.contrib.auth.models import AbstractUser, Group


# Create your models here.

class User(AbstractUser):
    profile_photo = models.ImageField(verbose_name="Photo de profile", null=True, blank=True)
    tel = models.CharField(max_length=12, verbose_name="Numéro de telephone")

    STUDENT = 'STUDENT'
    PROFESSOR = 'PROFESSOR'
    ADMINISTRATOR = 'ADMINISTRATOR'

    ROLE_CHOICES = (
        (STUDENT, 'Étudiant'),
        (PROFESSOR, 'Professeur'),
        (ADMINISTRATOR, 'Administrateur'),
    )

    role = models.CharField(choices=ROLE_CHOICES, max_length=20, verbose_name='Rôle', null=True)

    def __str__(self):
        return self.first_name + ' ' + self.last_name

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        if self.role == self.ADMINISTRATOR:
            group = Group.objects.get(name='administrators')
            group.user_set.add(self)
        elif self.role == self.PROFESSOR:
            group = Group.objects.get(name='professors')
            group.user_set.add(self)
        elif self.role == self.STUDENT:
            group = Group.objects.get(name='students')
            group.user_set.add(self)
