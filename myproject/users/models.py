from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class CustomUser(AbstractUser):
    name=models.CharField(max_length=100, blank=True, null= True)
    email=models.EmailField(blank=True, null=True)
    age = models.IntegerField(blank=True, null=True)

    def __str__(self):
        return super().__str__()