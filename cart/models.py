"""
===============================================================
FICHIER : cart/models.py
RÔLE : Gère le panier d'achat de chaque utilisateur
===============================================================
"""
from django.db import models
from django.contrib.auth.models import User
from store.models import Product   


class Cart(models.Model):
    """
    Le panier d'un utilisateur.
    Chaque utilisateur connecté a SON propre panier (relation 1-à-1).
    """
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='cart'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Panier de {self.user.username}"

    @property
    def total_price(self):
        """Calcule le prix total de tous les articles du panier"""
        return sum(item.subtotal for item in self.items.all())

    @property
    def total_items(self):
        """Compte le nombre total d'articles (en tenant compte des quantités)"""
        return sum(item.quantity for item in self.items.all())


class CartItem(models.Model):
    """
    Un article précis dans un panier.
    Exemple : "2 x Robe d'été, taille M"
    """
    cart = models.ForeignKey(
        Cart,
        on_delete=models.CASCADE,
        related_name='items'
    )
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE
    )
    quantity = models.PositiveIntegerField(default=1)
    size = models.CharField(max_length=10, blank=True, null=True)
    added_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('cart', 'product', 'size')

    def __str__(self):
        return f"{self.quantity} x {self.product.name}"

    @property
    def subtotal(self):
        """Prix de cet article x sa quantité"""
        return self.product.price * self.quantity
