from django.db import models

# Create your models here.
class test(models.Model):
    name=models.CharField(max_length=300)
    email=models.CharField(max_length=300)
    photo=models.ImageField()
