from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse
from django.utils.translation import gettext_lazy as _


class Product(models.Model):
    name = models.CharField(max_length=50)
    description = models.TextField(null=False, blank=True)
    price = models.DecimalField(max_digits=20, decimal_places=2)
    rating = models.PositiveSmallIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    discount = models.BooleanField(default=False)
    archived = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name="%(class)ss_created")

    def get_absolute_url(self):
        return reverse('shop_app:product_detail', kwargs={'pk': self.pk})

    def __str__(self):
        return f'pk:{ self.pk}; name: {self.name}'

    class Meta:
        verbose_name = _("Product")
        verbose_name_plural = _("Products")

def product_image_path(instance: 'ProductImage', filename: str) -> str:
    return f'products/product_{instance.product.name}/images/{filename}'

class ProductImage(models.Model):
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='images',
    )
    image = models.ImageField(upload_to=product_image_path)


class Order(models.Model):
    address = models.TextField(null=False, blank=True)
    promocode = models.CharField(max_length=20)
    created_at = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(User, on_delete=models.PROTECT)
    products = models.ManyToManyField(Product, related_name='orders')


    def __str__(self):
        return f'pk:{ self.pk}; name: {self.address}; user: {self.user}'

    class Meta:
        verbose_name = _("Order")
        verbose_name_plural = _("Orders")
