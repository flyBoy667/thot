from django.conf import settings
from django.db import models


# Create your models here.
class Administrator(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, primary_key=True)

    def __str__(self):
        return self.user.__str__()

    class Meta:
        permissions = [
            ('can_view_admin_dashboard', 'Can view admin dashboard')
        ]
