from shopapp.models import Product, Order
from rest_framework import serializers


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = 'pk', 'name', 'description', 'price', 'rating', 'created_at', 'discount', 'archived', 'created_by'


class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = 'pk', 'address', 'promocode', 'created_at', 'user', 'products'