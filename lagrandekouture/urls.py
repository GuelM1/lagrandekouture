
"""
===============================================================
FICHIER : lagrandekouture/urls.py
RÔLE : Comme un annuaire téléphonique — il dirige chaque URL
       vers la bonne page.
===============================================================
"""

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # Toutes les URLs de notre application boutique(store)
    # L'interface d'administration Django 
    # '' = page d'accueil
    path('admin/', admin.site.urls),
    path('', include('store.urls')),
    path('cart/', include('cart.urls')),    
    path('orders/', include('orders.urls')),    
    path('payments/', include('payments.urls')), 
    path('', include('django.contrib.auth.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
