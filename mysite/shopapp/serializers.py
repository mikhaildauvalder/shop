from rest_framework import serializers

from shopapp.models import Product, Order


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = 'pk', 'name', 'description', 'price', 'rating', 'created_at', 'discount', 'archived', 'created_by'


class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = 'pk', 'address', 'promocode', 'created_at', 'user', 'products'