from django.urls import include

from django.urls import path
from rest_framework.routers import DefaultRouter

from .views import (shop_index,
                    ProductsListView,
                    OrdersListView,
                    CreateProductView,
                    ProductDetailView,
                    ProductUpdateView,
                    ProductDeleteView,
                    OrderCreateView,
                    OrderDetailView,
                    OrderUpdateView,
                    OrderDeleteView,
                    OrdersExportView,
                    ProductViewSet,
                    OrderViewSet,
                    LatestProductFeed,
                    UserOrdersListView,
                    UserOrdersListExportView,
                    )


app_name = 'shop_app'

routers = DefaultRouter()
routers.register('products', ProductViewSet)
routers.register('orders', OrderViewSet)

urlpatterns = [
    path("", shop_index, name="index"),
    path('products/', ProductsListView.as_view(), name='products_list'),
    path('products/<int:pk>', ProductDetailView.as_view(), name='product_detail'),
    path('products/<int:pk>/update/', ProductUpdateView.as_view(), name='product_update'),
    path('products/<int:pk>/delete', ProductDeleteView.as_view(), name='product_delete'),
    path('orders/', OrdersListView.as_view(), name='orders_list'),
    path('orders-export/', OrdersExportView.as_view(), name='orders-export'),
    path('orders/create/', OrderCreateView.as_view(), name='create_order'),
    path('orders/<int:pk>/', OrderDetailView.as_view(), name='order_detail'),
    path('orders/<int:pk>/update/', OrderUpdateView.as_view(), name='order_update'),
    path('orders/<int:pk>/delete/', OrderDeleteView.as_view(), name='order_delete'),
    path('products/create/', CreateProductView.as_view(), name='create_product'),
    path('products/latest/feed/', LatestProductFeed(), name='products-feed'),
    path('users/<int:user_id>/orders/', UserOrdersListView.as_view(), name='user-orders-list'),
    path('users/<int:user_id>/orders/export/', UserOrdersListExportView.as_view(), name='user-orders-export'),


    path('api/', include(routers.urls)),
]