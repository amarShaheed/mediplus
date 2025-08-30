from django.db import models

# Create your models here.
class bookingdetails(models.Model):
    patientname=models.CharField(max_length=50)
    patientemail=models.CharField(max_length=50)
    patientphone=models.IntegerField(max_length=50)
    doctorname=models.CharField(max_length=50)
    bookingdate=models.CharField(max_length=50)
    healthproblem=models.CharField(max_length=50)
