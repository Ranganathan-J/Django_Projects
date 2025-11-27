from django.shortcuts import render, redirect, get_object_or_404
from .models import Cart
from store.models import Product    

# Create your views here.


def card_add(request, product_id):
    cart = Cart.objects.get_cart(request)
    product = get_object_or_404(Product, id=product_id, available=True)
    cart.add_product(product)
    return redirect('cart:cart_detail')


def cart_remove(request, product_id):
    cart = Cart.objects.get_cart(request)
    product = get_object_or_404(Product, id=product_id, available=True)
    cart.remove_product(product)
    return redirect('cart:cart_detail')

def cart_detail(request):
    cart = Cart.objects.get_cart(request)
    return render(request, 'templates/Cart_detail.html', {'cart': cart})