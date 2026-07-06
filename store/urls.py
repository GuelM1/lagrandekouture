"""
===============================================================
FICHIER : store/urls.py
RÔLE : Les URLs spécifiques à la boutique
       Chaque URL = une page différente du site
===============================================================
"""

from django.urls import path
from . import views

# Nom de l'application pour éviter les conflits entre apps
app_name = 'store'

urlpatterns = [
    path('home/', views.home, name='home'),

    # Boutique → http://monsite.com/shop/
    path('shop/', views.shop, name='shop'),
    path('product/<slug:slug>/', views.product_detail, name='product_detail'),
    path('about/', views.about_us, name='about_us'),        
    path('contact/', views.contact, name='contact'),         
    path('my-account/', views.my_account, name='my_account'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.register, name='register'),
]
