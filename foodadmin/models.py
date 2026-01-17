from django.db import models

# Create your models here.
class Adminven(models.Model):
    vendorname = models.CharField(max_length=100)
    email = models.EmailField(unique=True, max_length=200)
    password = models.CharField(max_length=100)
    filename = models.FileField(null=True, upload_to='')
    send = models.BooleanField(default=False)
    approve = models.BooleanField(default=False)


class Adminpur(models.Model):
    name = models.CharField(max_length=100)
    mail = models.EmailField(max_length=100)
    password = models.CharField(max_length=100)
    phone = models.PositiveBigIntegerField(unique=True)


class Admintech(models.Model):
    name = models.CharField(max_length=100)
    mail = models.EmailField(max_length=100)
    password = models.CharField(max_length=100)
    phone = models.PositiveBigIntegerField(unique=True)


class Adminpro(models.Model):
    name = models.CharField(max_length=100)
    mail = models.EmailField(max_length=100)
    password = models.CharField(max_length=100)
    phone = models.PositiveBigIntegerField(unique=True)