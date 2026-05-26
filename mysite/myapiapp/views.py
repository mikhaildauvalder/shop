from django.shortcuts import render
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView
from .serializers import ProductSerializer, OrderSerializer

from shopapp.models import Product, Order


class ProductListView(APIView):
    def get(self, request: Request) -> Response:
        products = Product.objects.all()
        serialized = ProductSerializer(products, many=True)
        return Response({'products': serialized.data})

class OrderListView(APIView):
    def get(self, request: Request) -> Response:
        orders = Order.objects.all()
        serialized = OrderSerializer(orders, many=True)
        return Response({'orders': serialized.data})