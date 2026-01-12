from decimal import Decimal
from django.core.management.base import BaseCommand
from django.utils import lorem_ipsum
from api.models import User, Product


class Command(BaseCommand):
    help = 'Creates application data'

    def handle(self, *args, **kwargs):
        # get or create superuser
        user = User.objects.filter(username='admin').first()
        if not user:
            user = User.objects.create_superuser(username='admin', password='test')

        # create products - name, desc, price, stock
        if not Product.objects.count():
            products = [
                Product(name="Laptop", description=lorem_ipsum.paragraph(), price=Decimal('800.00'), stock=4),
                Product(name="Coffee Machine", description=lorem_ipsum.paragraph(), price=Decimal('70.99'), stock=6),
                Product(name="Digital Camera", description=lorem_ipsum.paragraph(), price=Decimal('350.99'), stock=4),
                Product(name="Watch", description=lorem_ipsum.paragraph(), price=Decimal('500.05'), stock=0),
            ]

            # create products
            Product.objects.bulk_create(products)

