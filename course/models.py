from django.db import models

from professor.models import Professor
from sector.models import Sector


# Create your models here.
class Course(models.Model):
    name = models.CharField(max_length=125, db_index=True)
    description = models.CharField(max_length=123)
    professor = models.ForeignKey(Professor, on_delete=models.SET_NULL, null=True)
    sector = models.ForeignKey(Sector, on_delete=models.SET_NULL, null=True)
