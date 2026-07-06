"""
===============================================================
FICHIER : store/models.py
RÔLE : Définit la structure de la base de données
       Un Model = une table dans la base de données
       Comme un tableau Excel avec des colonnes précises
===============================================================
"""

from django.db import models

class Category(models.Model):
    """
    Catégorie des produits
    Exemples : Women, Men, Unisex
    """
    # Choix possibles pour le type de catégorie
    GENDER_CHOICES = [
        ('women', 'Women'),
        ('men', 'Men'),
        ('unisex', 'Unisex'),
    ]

    name = models.CharField(max_length=100)           # Nom de la catégorie
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, default='unisex') #Choix du genre ou Sexe               
    created_at = models.DateTimeField(auto_now_add=True)  #Date de Création

    class Meta:
        verbose_name = 'Category'
        verbose_name_plural = 'Categories'
        ordering = ['name']

    def __str__(self):
        # Ce que Django affiche dans l'admin pour identifier la catégorie
        return f"{self.name} ({self.get_gender_display()})"


class Product(models.Model):
    """
    Produit (un habit) vendu dans la boutique
    Chaque produit appartient à une catégorie
    """
    # Tailles disponibles
    SIZE_CHOICES = [
        ('XS', 'XS'), ('S', 'S'), ('M', 'M'),
        ('L', 'L'), ('XL', 'XL'), ('XXL', 'XXL'),('ALL', 'ALL'),
    ]

    name = models.CharField(max_length=200)           # Nom du produit
    category = models.ForeignKey(                      # Lien vers la catégorie
        Category,
        on_delete=models.CASCADE,
        null=True,
        related_name='products'
    )
    description = models.TextField()                  # Description du produit
    price = models.DecimalField(max_digits=10, decimal_places=2)  # Prix
    old_price = models.DecimalField(                  # Ancien prix (pour les soldes)
        max_digits=10, decimal_places=2,
        blank=True, null=True
    )
    image = models.ImageField(upload_to='products/')  # Photo du produit
    image2 = models.ImageField(upload_to='products/', blank=True, null=True)
    sizes = models.CharField(max_length=50,choices=SIZE_CHOICES)  # Tailles dispo  models.CharField(max_length=10, , default='unisex')
    is_featured = models.BooleanField(default=False)  # Mis en avant sur la page d'accueil ?
    is_new = models.BooleanField(default=False)        # Nouveau produit ?
    in_stock = models.BooleanField(default=True)       # En stock ?
    slug = models.SlugField(max_length=50, default='dresses')               # URL propre ex: "women-dresses"
    created_at = models.DateTimeField(auto_now_add=True) #Date

    class Meta:
        verbose_name = 'Product'
        verbose_name_plural = 'Products'
        ordering = ['-created_at']  # Les plus récents en premier

    def __str__(self):
        return self.name

    @property
    def discount_percent(self):
        """Calcule le pourcentage de réduction"""
        if self.old_price and self.old_price > self.price:
            return int(((self.old_price - self.price) / self.old_price) * 100)
        return 0

