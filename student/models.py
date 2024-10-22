from django.db import models
from django.conf import settings

from sector.models import Sector


# Create your models here.

class Student(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, primary_key=True)
    sector = models.ForeignKey(Sector, on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return self.user.__str__()

    class Meta:
        permissions = [
            ('can_view_student_home', 'Can view admin dashboard')
        ]
