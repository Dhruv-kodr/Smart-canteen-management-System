from django.db import models
from django.utils import timezone

# Create your models here.

class Order(models.Model):
    uid=models.CharField(max_length=30)
    pid=models.CharField(max_length=30)
    qty=models.PositiveIntegerField()
    ammount=models.DecimalField(max_digits=10, decimal_places=2)
    mode =models.CharField(max_length=20)
    transactionid=models.CharField(max_length=50,null=True, blank=True)
    status=models.CharField(max_length=20,default='pending')
    created_at=models.DateTimeField(default=timezone.now)
    
    def __str__(self):
        return f"Order {self.id} - {self.status}"
    
class Feedbacks(models.Model):
    uid=models.CharField(max_length=30)
    details=models.CharField(max_length=100)
    name=models.CharField(max_length=50)
    desc=models.CharField(max_length=500)
    created_at=models.DateTimeField(default=timezone.now)
    
    def __str__(self):
        return f"Feedback from {self.name}"
    
    
    
    