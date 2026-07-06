"""
===============================================================
FICHIER : orders/views.py
RÔLE : Crée une commande à partir du panier, et l'affiche ensuite
===============================================================
"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from cart.models import Cart
from .models import Order, OrderItem

@login_required
def create_order(request):
    cart, created = Cart.objects.get_or_create(user=request.user)

    if cart.total_items == 0:
        messages.warning(request, "Votre panier est vide.")
        return redirect('store:home')

    if request.method == 'POST':
        order = Order.objects.create(
            user=request.user,
            full_name=request.POST.get('full_name'),
            address=request.POST.get('address'),
            city=request.POST.get('city'),
            phone=request.POST.get('phone'),
            total_price=cart.total_price,   #recalcule le total au moment EXACT du clic
            status='pending',
        )

        for cart_item in cart.items.all():   # relit les quantités À JOUR depuis la BDD
            OrderItem.objects.create(
                order=order,
                product=cart_item.product,
                product_name=cart_item.product.name,
                quantity=cart_item.quantity,        # la quantité actuelle, pas une ancienne valeur
                size=cart_item.size,
                price_at_order=cart_item.product.price,
            )

        cart.items.all().delete()
        messages.success(request, "Votre commande a été créée avec succès !")
        return redirect('orders:order_detail', order_id=order.id)

    return render(request, 'orders/create_order.html', {'cart': cart})


    
@login_required
def order_detail(request, order_id):
    """Affiche le détail d'une commande précise"""
    order = get_object_or_404(Order, id=order_id, user=request.user)

    # Vérifie si un paiement existe, sans planter si ce n'est pas le cas
    payment = getattr(order, 'payment', None)

    return render(request, 'orders/order_detail.html', {
        'order': order,
        'payment': payment,
    })


@login_required
def order_history(request):
    """Liste toutes les commandes passées de l'utilisateur connecté"""
    orders = Order.objects.filter(user=request.user)
    return render(request, 'orders/order_history.html', {'orders': orders})