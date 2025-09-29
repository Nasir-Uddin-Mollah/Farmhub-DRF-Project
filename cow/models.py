from django.db import models
from django.conf import settings
from farm.models import Farm
# Create your models here.

class Cow(models.Model):
    tag = models.CharField(max_length=100)
    breed = models.CharField(max_length=100, blank=True)
    date_of_birth=models.DateField(null=True, blank=True)
    farm = models.ForeignKey(Farm, on_delete=models.CASCADE, related_name='cows')
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='cows')

    class Meta:
        unique_together = (('tag', 'farm'),)

    def __str__(self):
        return f"{self.tag} - {self.breed} - {self.farm.name}"
    

class Activity(models.Model):
    TYPE_VACCINATION = 'VACCINATION'
    TYPE_BIRTH = 'BIRTH'
    TYPE_HEALTH = 'HEALTH'
    TYPE_OTHER = 'OTHER'

    CHOICES = [
        (TYPE_VACCINATION, 'Vaccination'),
        (TYPE_BIRTH, 'Birth'),
        (TYPE_HEALTH, 'Health Check'),
        (TYPE_OTHER, 'Other'),
    ]

    type = models.CharField(max_length=15, choices=CHOICES)
    cow = models.ForeignKey(Cow, on_delete=models.CASCADE, related_name='activities')
    performed_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    date = models.DateField()
    note = models.TextField()
    
    def __str__(self):
        return f"{self.type} for {self.cow.tag}"
    

class MilkRecord(models.Model):
    farm = models.ForeignKey(Farm, on_delete=models.CASCADE, related_name='milk_records')
    cow = models.ForeignKey(Cow, on_delete=models.SET_NULL, null=True, blank=True, related_name='milk_records')
    recorded_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    yield_liters = models.DecimalField(max_digits=5, decimal_places=2)
    date = models.DateField()

    class Meta:
        indexes = [models.Index(fields=['farm', 'date']),]

    def __str__(self):
        return f"{self.yield_liters}L on {self.date} at {self.farm.name}"