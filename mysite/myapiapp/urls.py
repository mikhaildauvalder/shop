from django.urls import path
from rest_framework import urlpatterns

from myapiapp.views import ProductListView, OrderListView

app_name = 'myapiapp'

urlpatterns = [
    path('products/', ProductListView.as_view(), name='products'),
    path('orders/', OrderListView.as_view(), name='orders'),
]