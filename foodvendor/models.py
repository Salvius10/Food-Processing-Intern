from django.db import models


# Create your models here.
class Vendormodel(models.Model):
    vendorname = models.CharField(max_length=100)
    email = models.EmailField(unique=True, max_length=200)
    password = models.CharField(max_length=100)
    filename = models.FileField(null=True, upload_to='')
    account = models.CharField(null=True, max_length=200)
    about = models.CharField(null=True, max_length=1000)


class Datamodel(models.Model):
    product = models.CharField(max_length=200)
    category = models.CharField(max_length=100)
    fat_100g = models.FloatField()
    carbohydrates_100g = models.FloatField()
    sugars_100g = models.FloatField()
    proteins_100g = models.FloatField()
    salt_100g = models.FloatField()
    energy_100g = models.IntegerField()
    send = models.BooleanField(default=False)
    allow = models.BooleanField(default=False)
    email = models.EmailField(null=True)
    makefile = models.BooleanField(default=False)
    encfile = models.BooleanField(default=False)


class Newdatamodel(models.Model):
    product = models.CharField(max_length=200)
    category = models.CharField(max_length=100)
    fat_100g = models.FloatField()
    carbohydrates_100g = models.FloatField()
    sugars_100g = models.FloatField()
    proteins_100g = models.FloatField()
    salt_100g = models.FloatField()
    energy_100g = models.IntegerField()
    send = models.BooleanField(default=False)


class Sendtopur(models.Model):
    product = models.CharField(max_length=200)
    category = models.CharField(max_length=100)
    fat_100g = models.FloatField()
    carbohydrates_100g = models.FloatField()
    sugars_100g = models.FloatField()
    proteins_100g = models.FloatField()
    salt_100g = models.FloatField()
    energy_100g = models.IntegerField()

