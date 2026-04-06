from django.db import models
from django.contrib.auth.models import User


class Code(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    code = models.CharField(max_length=33)

    def __str__(self):
        return self.user.username


class manager(models.Model):
    Mname=models.CharField(max_length=20,primary_key=True)
    Mpas=models.CharField(max_length=15)
   
class manager1(models.Model):
    Mname=models.CharField(max_length=20,primary_key=True)
    Mpas=models.CharField(max_length=15)
    Mphone=models.CharField(max_length=10)
    Memail=models.CharField(max_length=35)
    Mloc=models.CharField(max_length=15)

   
