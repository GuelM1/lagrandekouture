"""
===============================================================
FICHIER : cart/views.py
RÔLE : Gère l'ajout, l'affichage et le paiement du panier
===============================================================
"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.contrib import messages
from django.views.decorators.http import require_POST
from store.models import Product
from .models import Cart, CartItem


@login_required
@require_POST
def add_to_cart(request, product_id):
    """
    Ajoute un produit au panier de l'utilisateur connecté.
    @login_required bloque l'accès si pas connecté et redirige vers le login.
    """
    product = get_object_or_404(Product, id=product_id)

    cart, created = Cart.objects.get_or_create(user=request.user)

    size = request.POST.get('size', '')
    quantity = int(request.POST.get('quantity', 1))

    cart_item, item_created = CartItem.objects.get_or_create(
        cart=cart,
        product=product,
        size=size,
        defaults={'quantity': quantity}
    )

    if not item_created:
        cart_item.quantity += quantity
        cart_item.save()

    return JsonResponse({
        'success': True,
        'message': f"{product.name} ajouté au panier !",
        'cart_total_items': cart.total_items,
    })


@login_required
@require_POST
def remove_from_cart(request, item_id):
    """
    Retire un article du panier (ou diminue sa quantité).
    """
    cart_item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
    cart_item.delete()

    cart = cart_item.cart
    return JsonResponse({
        'success': True,
        'cart_total_items': cart.total_items,
        'cart_total_price': str(cart.total_price),
    })


@login_required
def view_cart(request):
    """
    Affiche le contenu du panier de l'utilisateur connecté.
    """
    cart, created = Cart.objects.get_or_create(user=request.user)
    return render(request, 'cart/cart.html', {'cart': cart})


@login_required
def checkout(request):
    """
    Page de paiement — protégée par @login_required.
    """
    cart, created = Cart.objects.get_or_create(user=request.user)

    if cart.total_items == 0:
        messages.warning(request, "Votre panier est vide.")
        return redirect('store:home')

    return render(request, 'cart/checkout.html', {'cart': cart})


@login_required
@require_POST
def update_cart(request, item_id):
    """
    Met à jour la quantité d'un article du panier.
    Si la quantité tombe à 0 ou moins, l'article est retiré.
    """
    cart_item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)

    try:
        new_quantity = int(request.POST.get('quantity', 1))
    except ValueError:
        new_quantity = 1

    if new_quantity <= 0:
        cart_item.delete()
    else:
        cart_item.quantity = new_quantity
        cart_item.save()

    cart = cart_item.cart if new_quantity > 0 else Cart.objects.get(user=request.user)

    return JsonResponse({
        'success': True,
        'item_id': item_id,
        'item_subtotal': str(cart_item.subtotal) if new_quantity > 0 else '0.00',
        'cart_total_items': cart.total_items,
        'cart_total_price': str(cart.total_price),
        'removed': new_quantity <= 0,
    })

    