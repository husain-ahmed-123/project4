from django import forms
from .models import Product, Order, Cart, CartItem, OrderItem


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = '__all__'


class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = '__all__'


class CartForm(forms.ModelForm):
    class Meta:
        model = Cart
        fields = '__all__'


class CartItemForm(forms.ModelForm):
    class Meta:
        model = CartItem
        fields = '__all__'


class OrderItemForm(forms.ModelForm):
    class Meta:
        model = OrderItem
        fields = '__all__'