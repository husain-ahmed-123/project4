from django.db import models
from django.contrib.auth import get_user_model

class Product(models.Model):
    name = models.CharField(max_length=80,null=True)
    description = models.CharField(max_length=80,null=True)
    price = models.IntegerField()
    category = models.CharField(max_length=80,null=True)
    image = models.ImageField(upload_to='profiles/')
    stock = models.IntegerField()

class Order(models.Model):
    order_date = models.DateTimeField(auto_now_add=True)
    total_price = models.IntegerField()
    status = models.CharField(max_length=80,null=True)
    user = models.ForeignKey(get_user_model(), on_delete=models.CASCADE)

class Cart(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    user = models.OneToOneField(get_user_model(), on_delete=models.CASCADE)

class Cart_item(models.Model):
    quantity = models.IntegerField()
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)

class Order_item(models.Model):
    quantity = models.IntegerField()
    unit_price = models.IntegerField()
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)



