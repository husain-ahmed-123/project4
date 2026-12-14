from .models import Order_item,Cart_item,Cart,Order,Product
from django import forms

class ProductForm(forms.ModelForm):
    class Meta:
        model=Product
        fields=['name','description','price','category','image','stock']

class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['order_date','total_price','status','user']

class CartForm(forms.ModelForm):
    class Meta:
        model = Cart
        fields = ['created_at','user']

class Cart_itemFrom(forms.ModelForm):
    class Meta:
        model = Cart_item
        fields = ['quantity','cart','product']