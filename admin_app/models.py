from django.db import models

# Create your models here.
class doctordetails(models.Model):
    doctorphoto = models.ImageField()
    doctorname = models.CharField(max_length=500)
    doctoremail = models.CharField(max_length=500)
    # doctorphone = models.IntegerField(max_length=500)
    doctorphone = models.CharField(max_length=10)
    doctorspecification = models.CharField(max_length=500)
    doctorfees = models.CharField(max_length=500)
    
    
