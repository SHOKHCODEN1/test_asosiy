from django.db import models
from django.db.models import TextField, BooleanField
from django.forms import IntegerField


class Category(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=100)
    description = models.TextField()
    create_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Product(models.Model):
    title = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100)
    price = IntegerField()
    dicount_price = IntegerField()
    stock = IntegerField()
    category = TextField()
    description = TextField()
    is_available = BooleanField()

    def __str__(self):
        return self.title


class Customer(models.Model):
    full_name = models.CharField(max_length=120)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20, blank=True)
    address = models.TextField(blank=True)
    registered_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name



class Order(models.Model):
    customer = models.TextField()
    order_number = models.SlugField()
    total_amount = models.CharField(max_length=15)
    status = models.CharField(max_length=20)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.customer



class OrderItem(models.Model):
    order = models.TextField()
    product = models.TextField()
    quantity = models.PositiveIntegerField()
    price_at_purchase = models.DecimalField(max_digits=10, decimal_places=2)
    subtotal = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.order