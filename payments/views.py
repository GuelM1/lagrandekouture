"""
===============================================================
FICHIER : payments/views.py
RÔLE : Simule le traitement d'un paiement (à connecter plus tard
       à un vrai prestataire comme Stripe, Flutterwave, etc.)
===============================================================
"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from orders.models import Order
from .models import Payment


@login_required
def process_payment(request, order_id):
    """
    Page de paiement pour une commande précise.
    Pour l'instant, c'est une SIMULATION — il faudra connecter
    un vrai prestataire de paiement plus tard (Stripe, Flutterwave...).
    """
    order = get_object_or_404(Order, id=order_id, user=request.user)

    # Empêche de payer deux fois la même commande
    if hasattr(order, 'payment') and order.payment.status == 'success':
        messages.info(request, "Cette commande a déjà été payée.")
        return redirect('orders:order_detail', order_id=order.id)

    if request.method == 'POST':
        method = request.POST.get('method', 'card')

        payment, created = Payment.objects.get_or_create(
            order=order,
            defaults={'amount': order.total_price, 'method': method}
        )

        # --- SIMULATION : ici, on suppose que le paiement réussit toujours ---
        # Plus tard, tu remplaceras ce bloc par un vrai appel API
        # vers Stripe, Flutterwave, MTN Mobile Money, etc.
        payment.status = 'success'
        payment.method = method
        payment.save()

        order.status = 'paid'
        order.save()

        messages.success(request, "Paiement effectué avec succès !")
        return redirect('orders:order_detail', order_id=order.id)

    return render(request, 'payments/process_payment.html', {'order': order})