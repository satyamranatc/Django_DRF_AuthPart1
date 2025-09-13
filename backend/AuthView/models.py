from django.db import models

# Create your models here.

class UserModel(models.Model):
    fullName = models.CharField(max_length=100)
    avatar = models.CharField(max_length=255)
    email = models.CharField(max_length=100)
    password = models.CharField(max_length=100)