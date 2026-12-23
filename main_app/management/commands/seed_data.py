from decimal import Decimal

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.db import transaction

# Change "shop" to the name of your app
from main_app.models import Cart, CartItem, Order, OrderItem, Product

# (name, description, price, category, stock)
DEVICES = [
    ("iPhone 15", "6.1-inch display, 128GB storage", "699.00", "Phones", 25),
    ("Samsung Galaxy S24", "6.2-inch AMOLED display, 256GB storage", "749.00", "Phones", 30),
    ("Google Pixel 8", "6.2-inch display, 128GB storage", "599.00", "Phones", 18),
    ("MacBook Air 13", "M3 chip, 8GB RAM, 256GB SSD", "1099.00", "Laptops", 12),
    ("Dell XPS 13", "13-inch laptop, 16GB RAM, 512GB SSD", "1199.00", "Laptops", 10),
    ("Lenovo ThinkPad E14", "14-inch business laptop, 16GB RAM", "849.00", "Laptops", 15),
    ("iPad Air", "11-inch tablet, 128GB storage", "599.00", "Tablets", 20),
    ("Samsung Galaxy Tab S9", "11-inch tablet with S Pen", "799.00", "Tablets", 14),
    ("Sony WH-1000XM5", "Wireless noise-cancelling headphones", "349.00", "Audio", 40),
    ("AirPods Pro", "Wireless earbuds with noise cancellation", "249.00", "Audio", 50),
    ("Apple Watch Series 9", "GPS smartwatch", "399.00", "Wearables", 22),
    ("Logitech MX Master 3S", "Wireless ergonomic mouse", "99.99", "Accessories", 60),
]


class Command(BaseCommand):
    help = "Add sample devices, a cart and an order"

    @transaction.atomic
    def handle(self, *args, **options):
        products = []
        for name, description, price, category, stock in DEVICES:
            product, _ = Product.objects.get_or_create(
                name=name,
                defaults={
                    "description": description,
                    "price": Decimal(price),
                    "category": category,
                    "stock": stock,
                },
            )
            products.append(product)

        User = get_user_model()
        user, created = User.objects.get_or_create(**{User.USERNAME_FIELD: "demo_user"})
        if created:
            user.set_unusable_password()
            user.save()

        cart, _ = Cart.objects.get_or_create(user=user)
        for product, quantity in [(products[0], 1), (products[9], 2)]:
            CartItem.objects.get_or_create(
                cart=cart, product=product, defaults={"quantity": quantity}
            )

        if not Order.objects.filter(user=user).exists():
            order = Order.objects.create(user=user, status="paid")
            total = Decimal("0")
            for product, quantity in [(products[3], 1), (products[11], 2)]:
                item = OrderItem.objects.create(
                    order=order,
                    product=product,
                    quantity=quantity,
                    unit_price=product.price,
                )
                total += item.subtotal
            order.total_price = total
            order.save()

        self.stdout.write(self.style.SUCCESS("Sample data added."))