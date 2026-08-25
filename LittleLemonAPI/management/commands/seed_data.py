from django.core.management.base import BaseCommand
from LittleLemonAPI.models import Category, MenuItem

class Command(BaseCommand):
    help = 'Seeds the database with sample menu items'

    def handle(self, *args, **kwargs):
        # Create categories
        categories = ['Appetizers', 'Main Course', 'Desserts', 'Drinks']
        cat_objects = {}
        for cat in categories:
            slug = cat.lower().replace(' ', '-')
            obj, _ = Category.objects.get_or_create(title=cat, defaults={'slug': slug})
            cat_objects[cat] = obj

        # Create menu items
        menu_items = [
            ('Bruschetta', 'Appetizers', 6.99, True),
            ('Caesar Salad', 'Appetizers', 8.50, False),
            ('Margherita Pizza', 'Main Course', 12.99, True),
            ('Lasagna', 'Main Course', 14.50, False),
            ('Tiramisu', 'Desserts', 6.50, True),
            ('Lemonade', 'Drinks', 3.00, False),
        ]

        for title, cat_name, price, featured in menu_items:
            MenuItem.objects.get_or_create(
                title=title,
                category=cat_objects[cat_name],
                price=price,
                featured=featured,
            )

        self.stdout.write(self.style.SUCCESS('Sample data created!'))