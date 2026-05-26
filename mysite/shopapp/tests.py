from django.contrib.auth.models import User, Permission
from django.contrib.contenttypes.models import ContentType
from django.test import TestCase
from django.urls import reverse

from .models import Order



class OrderDetailViewTestCase(TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.user = User.objects.create_user(username='bob', password='qwerty')
        content_type = ContentType.objects.get_for_model(Order)
        view_order_perm = Permission.objects.get(content_type=content_type, codename='view_order')
        cls.user.user_permissions.add(view_order_perm)

    @classmethod
    def tearDownClass(cls):
        cls.user.delete()

    def setUp(self):
        self.client.force_login(self.user)
        self.order = Order.objects.create(
            address= 'Moscow',
            promocode= '1234',
            user= self.user
                                          )

    def tearDown(self):
        super().tearDownClass()
        self.order.delete()

    def test_order_details(self):
        response = self.client.get(reverse('shop_app:order_detail', kwargs={'pk' : self.order.pk}))
        order_in_context = response.context['object']
        self.assertContains(response, self.order.address)
        self.assertContains(response, self.order.promocode)
        self.assertEqual(order_in_context.pk, self.order.pk)

class OrdersExportTestCase(TestCase):
    fixtures = [
        'products-fixture.json',
        'users-fixture.json',
        'orders-fixture.json'
    ]
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.user = User.objects.create_user(username='jack', password='qwerty', is_staff=True,)

    @classmethod
    def tearDownClass(cls):
        cls.user.delete()

    def setUp(self):
        self.client.force_login(self.user)

    def test_orders_export(self):
        response = self.client.get(reverse('shop_app:orders-export'))
        self.assertEqual(response.status_code, 200)
        orders = Order.objects.order_by('pk').all()
        expected_data = [
            {
                'pk': order.pk,
                'address': order.address,
                'promocode': order.promocode,
                'user': order.user.pk,
                'products': list(order.products.values_list('pk', flat=True))
            }
            for order in orders
        ]
        orders_data = response.json()
        print(expected_data)
        print(orders_data)
        self.assertEqual(
            orders_data['orders'],
            expected_data
        )
