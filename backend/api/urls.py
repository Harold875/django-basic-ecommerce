from django.urls import path

from . import views

urlpatterns = [
    path('products/', views.products),
    path('cart-items/', views.CartItemsView.as_view()),
]
