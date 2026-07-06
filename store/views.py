"""
===============================================================
FICHIER : store/views.py
RÔLE : Les vues = les "serveurs" qui préparent les données
       et les envoient vers les pages HTML.
       Vue = ce que l'utilisateur voit quand il visite une URL
===============================================================
"""

from django.contrib.auth import logout
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from django.shortcuts import redirect, render, get_object_or_404
from .models import Product, Category
from django.contrib.auth.decorators import login_required
from orders.models import Order
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from .forms import CustomRegisterForm

def home(request):
    """
        Vue de la page d'accueil
        Récupère les produits mis en avant et les envoie au template HTML
    """
    # Récupère les produits féminins mis en avant (max 8)
    women_products = Product.objects.filter(
        category__gender='women',
        is_featured=True
    )[:8]

    # Récupère les produits masculins mis en avant (max 8)
    men_products = Product.objects.filter(
        category__gender='men',
        is_featured=True
    )[:8]

    # Récupère les produits mixtes mis en avant (max 8)
    unisex_products = Product.objects.filter(
        category__gender='unisex',
        is_featured=True
    )[:8]

    # Produits pour le carousel (les plus récents, toutes catégories)
    carousel_products = Product.objects.filter(is_featured=True)[:5]
    products = Product.objects.all()
    # On envoie toutes ces données au template HTML
    context = {
        'women_products': women_products,
        'men_products': men_products,
        'unisex_products': unisex_products,
        'carousel_products': carousel_products,
    }
    
    return render(request, 'store/home.html', context)


def shop(request):
    """
    Vue de la page boutique — affiche tous les produits avec filtres et recherche.
    """
    # On commence avec TOUS les produits, puis on réduit petit à petit
    products = Product.objects.all()

    # ===== 1. FILTRE PAR GENRE (onglets Women / Men / Unisex) =====
    selected_gender = request.GET.get('gender', '')
    if selected_gender:
        products = products.filter(category__gender=selected_gender)

    # ===== 2. RECHERCHE PAR MOT-CLÉ =====
    search = request.GET.get('q', '').strip()
    if search:
        # Q permet de chercher dans PLUSIEURS champs à la fois avec un OU logique
        from django.db.models import Q
        products = products.filter(
            Q(name__icontains=search) | Q(description__icontains=search)
        )

    # ===== 3. FILTRE PAR CATÉGORIE (sidebar) =====
    selected_cat = request.GET.get('category', '')
    if selected_cat:
        products = products.filter(category__id=selected_cat)

    # ===== 4. FILTRE PAR PRIX (min / max) =====
    price_min = request.GET.get('price_min', '')
    price_max = request.GET.get('price_max', '')
    if price_min:
        products = products.filter(price__gte=price_min)
    if price_max:
        products = products.filter(price__lte=price_max)

    # ===== 5. FILTRE NOUVEAUTÉS UNIQUEMENT =====
    new_only = request.GET.get('new_only', '')
    if new_only:
        products = products.filter(is_new=True)

    # ===== 6. TRI =====
    sort = request.GET.get('sort', 'newest')
    if sort == 'price_asc':
        products = products.order_by('price')
    elif sort == 'price_desc':
        products = products.order_by('-price')
    elif sort == 'name_asc':
        products = products.order_by('name')
    else:  # 'newest' par défaut
        products = products.order_by('-created_at')

    # ===== Données complémentaires pour le template =====
    categories = Category.objects.all()
    total_count = products.count()

    context = {
        'products': products,
        'categories': categories,
        'total_count': total_count,
        'selected_gender': selected_gender,
        'selected_cat': selected_cat,
        'search': search,
        'price_min': price_min,
        'price_max': price_max,
        'sort': sort,
    }
    return render(request, 'store/shop.html', context)

def product_detail(request, slug):
    """
    Page détail — affiche TOUS les produits partageant ce slug
    (gère le cas où plusieurs produits ont accidentellement le même slug).
    """
    products = Product.objects.filter(slug=slug)

    if not products.exists():
        # Aucun produit trouvé du tout → vraie page 404
        from django.http import Http404
        raise Http404("Aucun produit trouvé avec ce slug.")

    # Le premier produit sert de référence pour les "produits similaires"
    main_product = products.first()

    related_products = Product.objects.filter(
        category=main_product.category
    ).exclude(slug=slug)[:4]

    context = {
        'products': products,           # ⚠️ Pluriel maintenant — la liste complète
        'related_products': related_products,
    }
    return render(request, 'store/product_detail.html', context)
    

def about_us(request):
    """
    Page "À propos" — simple page d'information, pas besoin de connexion.
    """
    return render(request, 'store/about_us.html')


def contact(request):
    """
    Page de contact — envoie un vrai email à l'équipe Grand Kouture.
    """
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message_content = request.POST.get('message')

        # Construit le contenu de l'email
        subject = f"Nouveau message de contact de {name}"
        full_message = (
            f"Nom : {name}\n"
            f"Email : {email}\n\n"
            f"Message :\n{message_content}"
        )

        try:
            send_mail(
                subject=subject,
                message=full_message,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=['LaGrandeKoututre@gmail.com'], 
                fail_silently=False,
            )
            messages.success(request, "Votre message a bien été envoyé ! Nous vous répondrons rapidement.")
        except Exception as e:
            messages.error(request, "Une erreur est survenue lors de l'envoi. Veuillez réessayer.")

        return redirect('store:contact')

    return render(request, 'store/contact.html')

@login_required
def my_account(request):
    """
    Page "Mon compte" — protégée par @login_required.
    Si pas connecté, redirige automatiquement vers le login.
    """
    recent_orders = Order.objects.filter(user=request.user)[:5]

    context = {
        'recent_orders': recent_orders,
    }
    return render(request, 'store/my_account.html', context)

def logout_view(request):
    """
    Déconnecte l'utilisateur et le redirige vers la page d'accueil.
    """
    logout(request)
    messages.success(request, "Vous avez été déconnecté avec succès.")
    return redirect('store:home')


def register(request):
    """
    Page d'inscription — crée un nouveau compte utilisateur complet.
    """
    if request.method == 'POST':
        form = CustomRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f"Bienvenue {user.username} ! Votre compte a été créé.")
            return redirect('store:home')
    else:
        form = CustomRegisterForm()

    return render(request, 'registration/register.html', {'form': form})


