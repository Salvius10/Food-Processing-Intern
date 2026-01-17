from django.db import models


# Create your models here.
class Techmodel(models.Model):
    name = models.CharField(max_length=100)
    mail = models.EmailField(max_length=100)
    password = models.CharField(max_length=100)
    phone = models.PositiveBigIntegerField(unique=True)


class Encdata(models.Model):
    email = models.EmailField(max_length=200, null=True)
    file = models.FileField(null=True, upload_to='foodproduction/')
    key = models.CharField(max_length=1000)
    approve = models.BooleanField(default=False)

