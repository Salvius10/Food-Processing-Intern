from django.db import models


# Create your models here.
class Purchasemodel(models.Model):
    name = models.CharField(max_length=100)
    mail = models.EmailField(max_length=100)
    password = models.CharField(max_length=100)
    phone = models.PositiveBigIntegerField(unique=True)


class Purchaseapprove(models.Model):
    vendorname = models.CharField(max_length=100)
    email = models.EmailField(unique=True, max_length=200)
    password = models.CharField(max_length=100)
    itemname = models.CharField(max_length=100)
    itemquantity = models.IntegerField()

