from itertools import product
from os import name

from django.core.management import BaseCommand
from shopapp.models import Product


class Command(BaseCommand):
    def handle(self, *args, **options):
        self.stdout.write('Creating products')
        products = [
                    ['Notebook', 3000, 5],
                    ['Laptop', 2000, 4],
                    ['Smartphone', 1000, 5]
                    ]
        for product in products:
            new_product, crated = Product.objects.get_or_create(
                name=product[0],
                price=product[1],
                rating=product[2]
            )
            self.stdout.write('Product Created')
