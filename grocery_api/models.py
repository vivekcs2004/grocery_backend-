from django.db import models
from django.contrib.auth.models import User

class Grocery(models.Model):

    name = models.CharField(max_length=200)
    CATEGORY_CHOICES = [
        ('Vegetables', 'Vegetables'),
        ('Fruits', 'Fruits'),
        ('Dairy', 'Dairy'),
        ('Beverages', 'Beverages'),
        ('Snacks', 'Snacks'),
        ('Other', 'Other'),
    ]
    category = models.CharField(max_length=20,choices=CATEGORY_CHOICES)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.IntegerField()
    expiry_date = models.DateField(null=True, blank=True)
    owner = models.ForeignKey(User,on_delete=models.CASCADE)
    created_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name