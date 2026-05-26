from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin, UserPassesTestMixin
from django.contrib.syndication.views import Feed
from django.core.cache import cache
from django.shortcuts import render, reverse, redirect, get_object_or_404
from django.http import HttpResponse, HttpRequest, HttpResponseRedirect, JsonResponse
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.viewsets import ModelViewSet
from django_filters.rest_framework import DjangoFilterBackend
from myapiapp.serializers import ProductSerializer, OrderSerializer
from shopapp.models import Product, Order
from django.contrib.auth.models import User
from .serializers import OrderSerializer





def shop_index(request: HttpRequest):
    products = [
        {
            "name": "Ноутбук",
            "description": "Мощный ноутбук для программирования",
            "price": 12345.50,
            "is_on_sale": True,
        },
        {
            "name": "Мышь",
            "description": None,
            "price": 999.99,
            "is_on_sale": False,
        },
    ]
    context = {
        'products' : products
    }
    return render(request, 'shopapp/shop-index.html', context=context)

class ProductsListView(ListView):
    template_name = 'shopapp/products_list.html'
    queryset = Product.objects.filter(archived=False)
    context_object_name = 'products'


class UserOrdersListView(LoginRequiredMixin, ListView):
    template_name = 'shopapp/user-orders-list.html'
    context_object_name = 'orders'

    def get_queryset(self):
        self.owner = get_object_or_404(User, pk=self.kwargs['user_id'])
        return Order.objects.filter(user=self.owner)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['selected_user'] = self.owner
        return context


class OrdersListView(LoginRequiredMixin, ListView):
    template_name = 'shopapp/orders_list.html'
    model = Order
    context_object_name = 'orders'

class OrdersExportView(UserPassesTestMixin, View):
    def test_func(self):
        return self.request.user.is_staff

    def get(self, request: HttpRequest) -> JsonResponse:
        orders = Order.objects.order_by('pk').all()
        orders_data = [
            {
                'pk' : order.pk,
                'address' : order.address,
                'promocode' : order.promocode,
                'user' : order.user.pk,
                'products' : list(order.products.values_list('pk', flat=True))
            }
            for order in orders
        ]
        return JsonResponse({'orders' : orders_data})

class UserOrdersListExportView(LoginRequiredMixin, View):

    def get(self, request: HttpRequest, user_id) -> JsonResponse:
        self.owner = get_object_or_404(User, pk=user_id)
        cache_key = f'orders_data_export_{self.owner.pk}'

        data = cache.get(cache_key)
        if data is None:
            orders = Order.objects.filter(user_id=self.owner.pk).order_by('pk')
            serializer = OrderSerializer(orders, many=True)
            data = serializer.data
            cache.set(cache_key, data, 100)

        return JsonResponse(data, safe=False)

class ProductDetailView(DetailView):
    template_name = 'shopapp/product-detail.html'
    model = Product
    context_object_name = 'product'

class CreateProductView(PermissionRequiredMixin, CreateView):
    permission_required = 'shopapp.add_product'
    model = Product
    template_name = 'shopapp/create-product.html'
    fields = ['name', 'description', 'price', 'rating', 'discount', 'archived']
    success_url = reverse_lazy('shop_app:products_list')
    def form_valid(self, form):
        form.instance.created_by = self.request.user
        return super().form_valid(form)

class ProductUpdateView(UserPassesTestMixin, UpdateView):
    def test_func(self):
        product = self.get_object()
        return self.request.user.is_superuser or product.created_by == self.request.user

    model = Product
    fields = ['name', 'description', 'price', 'rating', 'discount', 'archived',]
    template_name_suffix = '_update_form'

    def get_success_url(self):
        return reverse_lazy('shop_app:product_detail', kwargs={'pk': self.object.pk})

class ProductDeleteView(DeleteView):
    model = Product
    template_name = 'shopapp/product_confirm_delete.html'
    success_url = reverse_lazy('shop_app:products_list')
    def form_valid(self, form):
        success_url = self.get_success_url()
        self.object.archived = True
        self.object.save()
        return HttpResponseRedirect(success_url)


class LatestProductFeed(Feed):
    title = 'Shop products latest'
    description = 'Updates on changes and addition shop products'
    link = reverse_lazy('shop_app:products_list')

    def items(self):
        return Product.objects.filter(archived=False).order_by('-created_at')[:10]

    def item_title(self, item: Product):
        return item.name

    def item_description(self, item: Product):
        return item.description[:100]



class OrderCreateView(CreateView):
    model = Order
    template_name = 'shopapp/create-order.html'
    fields = ['address', 'promocode', 'user', 'products']
    success_url = reverse_lazy('shop_app:orders_list')

class OrderDetailView(PermissionRequiredMixin, DetailView):
    permission_required = 'shopapp.view_order'
    model = Order
    template_name = 'shopapp/order-detail.html'
    context_object_name = 'order'

class OrderUpdateView(UpdateView):
    model = Order
    fields = ['address', 'promocode', 'user', 'products']
    template_name_suffix = '_update_form'

class OrderDeleteView(DeleteView):
    model = Order
    template_name = 'shopapp/order_confirm_delete.html'
    success_url = reverse_lazy('shop_app:orders_list')


class ProductViewSet(ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    filter_backends = [
        SearchFilter,
        OrderingFilter,
    ]
    search_fields = ['name', 'description']
    filterset_fields = [
        'name',
        'description',
        'price',
        'discount',
        'archived',
    ]
    ordering_fields = [
        'name',
        'price',
        'discount',
    ]


class OrderViewSet(ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    filter_backends = [
        DjangoFilterBackend,
        OrderingFilter,
    ]
    filterset_fields = [
        'address',
        'promocode',
        'created_at',
        'user',
        'products',
    ]
    ordering_fields = [
        'user',
        'address'
    ]

