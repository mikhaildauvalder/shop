from csv import DictReader
from io import TextIOWrapper

from django.contrib import admin
from django.contrib.admin import ModelAdmin
from django.db.models import QuerySet
from django.http import HttpRequest, HttpResponse
from django.shortcuts import render, redirect
from django.urls import path

from .forms import CSVImportForm
from .models import Product, Order

#many to many svyaz'
class OrderInline(admin.TabularInline):
    model = Product.orders.through

@admin.action(description='Archive products')
def mark_archived(modeladmin: ModelAdmin, request: HttpRequest, queryset: QuerySet):
    queryset.update(archived=True)

@admin.action(description='Unarchive products')
def mark_unarchived(modeladmin: ModelAdmin, request: HttpRequest, queryset: QuerySet):
    queryset.update(archived=False)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    actions = [
        mark_archived,
        mark_unarchived,
    ]
    fieldsets = [
        (None,{
        'fields' : ('name', 'description', 'rating', 'created_by')
    }),
        ('Price options', {
            'fields' : ('price', 'discount'),
            'classes' : ('collapse',),
        }),
        ('Extra options', {
            'fields' : ('archived',),
            'classes' : ('collapse',),
            'description' : ('For soft delete',)
        })
                 ]
    # many to many svyaz'
    inlines = [
        OrderInline
    ]
    list_display = 'pk', 'name','price', 'description_short', 'rating', 'created_at', 'discount', 'archived'
    list_display_links = 'name',
    search_fields = 'name', 'price'

    def description_short(self, obj: Product) -> str:
        if len(obj.description) < 90:
            return obj.description
        return obj.description[:90] + '...'



#many to many svyaz'
class ProductInline(admin.TabularInline):
    model = Order.products.through

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    change_list_template = 'shopapp/orders-changelist.html'
    # many to many svyaz'
    inlines = [
        ProductInline
    ]
    list_display = 'pk', 'address', 'promocode', 'created_at', 'user_verbose'
    list_display_links = 'address',
    search_fields = 'address',

    # podgruzka srazu vsex userov dlya vseh zapisey
    def get_queryset(self, request):
        return Order.objects.select_related('user')

    def user_verbose(self, obj: Order):
        return obj.user.first_name or obj.user.username

    def import_csv(self, request: HttpRequest) -> HttpResponse:
        if request.method == 'POST':
            form = CSVImportForm()
            context = {
                'form': form,
            }
            return render(request, 'admin/csv-form.html', context)
        form = CSVImportForm(request.POST, request.FILES)
        if not form.is_valid():
            form = CSVImportForm()
            context = {
                'form': form,
            }
            return render(request, 'admin/csv-form.html', context, status=400)

        csv_file = TextIOWrapper(
            form.files['csv_file'].file,
            encoding=request.encoding
        )
        reader = DictReader(csv_file)
        for row in reader:
            product_ids_raw = row.pop('products', '')
            product_ids = [
                int(pk.strip())
                for pk in product_ids_raw.split(',')
                if pk.strip()
            ]

            order = Order.objects.create(**row)

            products = Product.objects.filter(pk__in=product_ids)
            order.products.set(products)

        self.message_user(request, 'Data from CSV was imported')
        return redirect('..')


    def get_urls(self):
        urls = super().get_urls()
        new_urls = [
            path(
                'import_orders_csv',
                self.import_csv,
                name='import_orders_csv'
            )
        ]
        return new_urls + urls