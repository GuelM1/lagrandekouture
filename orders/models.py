"""
===============================================================
FICHIER : orders/models.py
RÔLE : Garde une trace permanente des commandes passées
===============================================================
"""
from django.db import models
from django.contrib.auth.models import User
from store.models import Product


class Order(models.Model):
    """
    Une commande passée par un utilisateur.
    Créée au moment du checkout, à partir du contenu de son panier.
    """
    STATUS_CHOICES = [
        ('pending', 'En attente de paiement'),
        ('paid', 'Payée'),
        ('shipped', 'Expédiée'),
        ('delivered', 'Livrée'),
        ('cancelled', 'Annulée'),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='orders'
    )
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')

    # Adresse de livraison (on la copie ici plutôt que de pointer vers un profil
    # qui pourrait changer plus tard — une commande passée doit rester figée)
    full_name = models.CharField(max_length=200)
    address = models.CharField(max_length=255)
    city = models.CharField(max_length=100)
    phone = models.CharField(max_length=30)

    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Commande #{self.id} - {self.user.username}"


class OrderItem(models.Model):
    """
    Un article précis dans une commande.
    On COPIE le prix au moment de la commande (price_at_order),
    pour garder une trace fidèle même si le produit change de prix plus tard.
    """
    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name='items'
    )
    product = models.ForeignKey(
        Product,
        on_delete=models.SET_NULL,
        null=True
    )
    product_name = models.CharField(max_length=200)  # copie, au cas où le produit serait supprimé
    quantity = models.PositiveIntegerField(default=1)
    size = models.CharField(max_length=10, blank=True, null=True)
    price_at_order = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.quantity} x {self.product_name}"

    @property
    def subtotal(self):
        return self.price_at_order * self.quantity