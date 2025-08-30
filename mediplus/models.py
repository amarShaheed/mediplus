from django.db import models

class userdetailss(models.Model):
    userphoto = models.ImageField()
    username = models.CharField(max_length=500)
    useremail = models.CharField(max_length=500)
    # userphone = models.IntegerField(max_length=10)
    userphone = models.CharField(max_length=10)
    userpassword = models.CharField(max_length=500)
    userage = models.CharField( max_length=500)
    
    

    
    


    
