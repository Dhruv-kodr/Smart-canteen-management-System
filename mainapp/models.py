from django.db import models

# Create your models here.
class Student(models.Model):
    uid=models.AutoField(primary_key=True)
    name=models.CharField(max_length=30)
    email=models.CharField(max_length=40,unique=True)
    number=models.CharField(max_length=40)
    password=models.CharField(max_length=40)
    
    def __str__(self):
        return self.name
    
class Admin(models.Model):
    email=models.CharField(max_length=40)
    password=models.CharField(max_length=40)