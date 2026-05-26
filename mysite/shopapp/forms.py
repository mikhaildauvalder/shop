from django import forms
from .models import Product, Order


class ProductCreateForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'description', 'price', 'rating']


class CreateOrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['user', 'address', 'promocode', 'products']

class CSVImportForm(forms.Form):
    csv_file = forms.FileField()