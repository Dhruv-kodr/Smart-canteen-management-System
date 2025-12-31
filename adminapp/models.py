from django.db import models

# Create your models here.
class Product(models.Model):
    name=models.CharField(max_length=20,unique=True)
    price=models.DecimalField(max_digits=10, decimal_places=2)
    cat=models.CharField(max_length=20)
    pic=models.FileField(max_length=100,upload_to='product')
    desc=models.CharField(max_length=255)
    
    def __str__(self):
        return self.name
    
class Cart(models.Model):
    pid=models.CharField(max_length=10)
    uid=models.CharField(max_length=10)
    qty=models.PositiveIntegerField(default=1)
    
    def __str__(self):
        return f"Cart item {self.id}"
