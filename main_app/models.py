from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=80,null=True)
    description = models.CharField(max_length=80,null=True)
    price = models.IntegerField()
    category = models.CharField(max_length=80,null=True)
    image = models.ImageField()
    stock = models.IntegerField()

class Order(models.Model):
    user_id = models.AutoField(primary_key=True)
    order_date = models.DateTimeField(auto_now_add=True)
    total_price = models.IntegerField()
    status = models.CharField(max_length=80,null=True)
class Cart(models.Model):
    user_id = models.AutoField(primary_key=True)
    created_at = models.DateTimeField(auto_now_add=True)
class Cart_item(models.Model):
    cart_id = models.IntegerField()
    product_id = models.IntegerField()
    quantity = models.IntegerField()
class Order_item(models.Model):
    order_id = models.IntegerField()
    product_id = models.IntegerField()
    quantity = models.IntegerField()
    unit_price = models.IntegerField()
