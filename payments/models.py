"""
===============================================================
FICHIER : payments/models.py
RÔLE : Garde une trace de chaque tentative de paiement
===============================================================
"""
from django.db import models
from orders.models import Order


class Payment(models.Model):
    """
    Un paiement lié à une commande précise.
    """
    METHOD_CHOICES = [
        ('card', 'Carte bancaire'),
        ('mobile_money', 'Mobile Money'),
        ('cash_on_delivery', 'Paiement à la livraison'),
    ]
    STATUS_CHOICES = [
        ('pending', 'En attente'),
        ('success', 'Réussi'),
        ('failed', 'Échoué'),
    ]

    order = models.OneToOneField(
        Order,
        on_delete=models.CASCADE,
        related_name='payment'
    )
    method = models.CharField(max_length=20, choices=METHOD_CHOICES, default='card')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    transaction_id = models.CharField(max_length=100, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Paiement #{self.id} - Commande #{self.order.id} ({self.get_status_display()})"