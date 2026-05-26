from django.core.management import BaseCommand
from django.contrib.auth.models import User
from shopapp.models import Product, Order


class Command(BaseCommand):
    def handle(self, *args, **options):
        self.stdout.write('Creating order')
        user = User.objects.get(username='mikhail')
        product = Product.objects.get(name='Smartphone')
        order, created = Order.objects.get_or_create(
            address='St.Petersburg',
            promocode='12345',
            user=user,
        )
        order.products.add(product)
        self.stdout.write('Order created')