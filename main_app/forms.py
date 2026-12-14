from .models import Order_item,Cart_item,Cart,Order,Product
from django import forms

class ProductForm(forms.ModelForm):
    class Meta:
        model=Product
        fields=['name','description','price','category','image','stock']

# class BookForm(forms.ModelForm):
#     class Meta:
#         model = Book
#         fields = ['title','published_year','in_print','author']