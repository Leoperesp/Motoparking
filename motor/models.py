from django.db import models
from django.conf import settings

# Create your models here.
class Motor(models.Model):
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='moto')
    brand = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    plate = models.CharField(max_length=20, unique=True)
    color = models.CharField(max_length=50)
    parquing_spot = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.plate} - {self.owner.username}"