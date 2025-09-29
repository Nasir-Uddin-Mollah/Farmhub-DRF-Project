from django.db import models
from django.conf import settings
# Create your models here.

class Farm(models.Model):
    name = models.CharField(max_length=100)
    location = models.TextField()
    agent = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='managed_farms')

    def __str__(self):
        return self.name