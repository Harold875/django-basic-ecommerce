from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView

from .serializers import ProductSerializer, CartItemSerializer
from .models import Product, Cart, CartItem, User

# Create your views here.
@api_view(['GET'])
def products(request):
    products = Product.objects.all()
    serializer = ProductSerializer(products, many=True)
    return Response(serializer.data)


class CartItemsView(APIView):
    # permission_classes = [IsAuthenticated]
    
    def get(self, request, format=None):
        # cart = Cart.objects.filter(user=request.user).first()
        cart = Cart.objects.first()
        cart_items = CartItem.objects.filter(cart=cart)
        cart_serializer = CartItemSerializer(cart_items, many=True)
        content = {
            # 'user': str(request.user),  # `django.contrib.auth.User` instance.
            'cartItems': cart_serializer.data
        }
        return Response(content)