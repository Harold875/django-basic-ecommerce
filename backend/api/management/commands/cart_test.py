import random
from django.core.management.base import BaseCommand
from api.models import User
from api.models import Cart, CartItem, Product


class Command(BaseCommand):
    help = 'Creates application data'
    def handle(self, *args, **kwargs):
        # create test users
        if not Product.objects.count() :
            print('Not product in Database.')
            return
        
        
        if not User.objects.count():
            print('Not User in Database.')
            return

        user = User.objects.last()
        cart = Cart.objects.create(user=user)
    
        products = Product.objects.all()

        for idx, product in enumerate(products):
            if idx > 2:
                break
            
            CartItem.objects.create(
                cart=cart,
                product=product,
                quantity=random.randint(1,3)
            )

        