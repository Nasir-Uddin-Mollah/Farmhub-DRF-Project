from django.db import models
from django.contrib.auth.models import AbstractUser
from farm.models import Farm
# Create your models here.

class User(AbstractUser):
    ROLE_SUPERADMIN = 'SUPERADMIN'
    ROLE_AGENT = 'AGENT'
    ROLE_FARMER = 'FARMER'

    CHOICES = [
        (ROLE_SUPERADMIN, 'SuperAdmin'),
        (ROLE_AGENT, 'Agent'),
        (ROLE_FARMER, 'Farmer'),
    ]

    role = models.CharField(max_length=15, choices=CHOICES, default=ROLE_FARMER)
    farm = models.ForeignKey(Farm, on_delete=models.SET_NULL, null=True, blank=True, related_name='farmers')

    def __str__(self):
        return f"{self.username} - {self.role}"