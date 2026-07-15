from django.core.management.base import BaseCommand
from store.models import Category, Product


class Command(BaseCommand):
    help = "Loads sample categories and products for testing"

    def handle(self, *args, **options):
        data = {
            "Electronics": [
                ("Wireless Mouse", 799, 25),
                ("Mechanical Keyboard", 2999, 15),
                ("USB-C Hub", 1499, 20),
                ("Bluetooth Earbuds", 1999, 30),
            ],
            "Books": [
                ("Clean Code", 599, 12),
                ("Design Patterns", 799, 8),
                ("The Pragmatic Programmer", 699, 10),
            ],
            "Fashion": [
                ("Cotton T-Shirt", 499, 50),
                ("Denim Jacket", 2499, 18),
                ("Running Shoes", 3499, 22),
            ],
        }

        for cat_name, products in data.items():
            category, _ = Category.objects.get_or_create(
                name=cat_name, slug=cat_name.lower().replace(" ", "-")
            )
            for name, price, stock in products:
                Product.objects.get_or_create(
                    category=category,
                    name=name,
                    slug=name.lower().replace(" ", "-"),
                    defaults={"price": price, "stock": stock, "description": f"A great {name}."}
                )
        self.stdout.write(self.style.SUCCESS("Sample data loaded successfully!"))
