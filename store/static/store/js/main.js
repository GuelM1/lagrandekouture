/*
===============================================================
FICHIER : store/static/store/js/main.js
RÔLE : Tout le JavaScript du site Grand Kouture
       Le JavaScript = ce qui rend le site "vivant" et interactif
===============================================================
*/

// On attend que la page soit complètement chargée avant d'exécuter le code
document.addEventListener('DOMContentLoaded', function () {

    /* ============================================================
       1. INITIALISATION DES ANIMATIONS AOS
       AOS = "Animate On Scroll" = animations quand on fait défiler
       ============================================================ */
    AOS.init({
        duration: 700,      // Durée de l'animation (en millisecondes)
        once: true,         // L'animation ne se joue qu'une seule fois
        offset: 80,         // Déclenche l'animation 80px avant l'élément
        easing: 'ease-out-cubic'
    });

    /* ============================================================
       2. BOUTON RETOUR EN HAUT DE PAGE
       Apparaît quand l'utilisateur descend plus de 400px
       ============================================================ */
    const backToTopBtn = document.getElementById('backToTop');

    if (backToTopBtn) {
        // Surveiller le défilement de la page
        window.addEventListener('scroll', function () {
            if (window.scrollY > 400) {
                // Montrer le bouton
                backToTopBtn.classList.add('visible');
            } else {
                // Cacher le bouton
                backToTopBtn.classList.remove('visible');
            }
        });

        // Quand on clique sur le bouton, remonter en haut en douceur
        backToTopBtn.addEventListener('click', function () {
            window.scrollTo({
                top: 0,
                behavior: 'smooth'  // Animation douce
            });
        });
    }

    /* ============================================================
       3. EFFET NAVBAR AU DÉFILEMENT
       La navbar change légèrement quand on descend dans la page
       ============================================================ */
    const navbar = document.querySelector('.gk-navbar');

    if (navbar) {
        window.addEventListener('scroll', function () {
            if (window.scrollY > 100) {
                // Ajouter une ombre quand on descend
                navbar.style.boxShadow = '0 4px 30px rgba(13, 40, 24, 0.3)';
            } else {
                navbar.style.boxShadow = 'none';
            }
        });
    }

    /* ============================================================
       4. COMPTEUR DU PANIER (simulation)
       Dans la version finale, ce sera connecté à la base de données
       ============================================================ */
    const cartBadge = document.querySelector('.cart-badge');
    let cartCount = 0;

    // Quand on clique sur "Add to Cart", on incrémente le compteur
    document.querySelectorAll('.btn-add-cart').forEach(function (btn) {
        btn.addEventListener('click', function () {
            cartCount++;

            if (cartBadge) {
                cartBadge.textContent = cartCount;

                // Animation rapide sur le badge
                cartBadge.style.transform = 'scale(1.5)';
                setTimeout(function () {
                    cartBadge.style.transform = 'scale(1)';
                }, 200);
            }

            // Message de confirmation
            showNotification('Item added to cart!', 'success');
        });
    });

    /* ============================================================
       5. NOTIFICATION TOAST (petit message qui apparaît et disparaît)
       ============================================================ */
    function showNotification(message, type) {
        // Créer l'élément notification
        const notification = document.createElement('div');
        notification.className = `gk-notification gk-notification-${type}`;
        notification.innerHTML = `
            <i class="fas fa-check-circle me-2"></i>
            ${message}
        `;

        // Style de la notification
        Object.assign(notification.style, {
            position: 'fixed',
            bottom: '80px',
            right: '30px',
            background: '#1a3a2a',
            color: '#c9a84c',
            border: '1px solid rgba(201, 168, 76, 0.4)',
            padding: '12px 24px',
            fontFamily: "'Josefin Sans', sans-serif",
            fontSize: '11px',
            letterSpacing: '2px',
            textTransform: 'uppercase',
            zIndex: '9999',
            transform: 'translateX(100%)',
            transition: 'transform 0.4s cubic-bezier(0.4, 0, 0.2, 1)',
            boxShadow: '0 8px 30px rgba(0,0,0,0.2)'
        });

        document.body.appendChild(notification);

        // Animer l'entrée
        setTimeout(function () {
            notification.style.transform = 'translateX(0)';
        }, 10);

        // Faire disparaître après 3 secondes
        setTimeout(function () {
            notification.style.transform = 'translateX(150%)';
            setTimeout(function () {
                notification.remove();
            }, 400);
        }, 3000);
    }

    /* ============================================================
       6. BOUTONS WISHLIST (cœur)
       Permet de sauvegarder ses articles favoris
       ============================================================ */
    document.querySelectorAll('.action-btn').forEach(function (btn) {
        btn.addEventListener('click', function () {
            const icon = this.querySelector('i');

            if (icon && icon.classList.contains('fa-heart')) {
                // Basculer entre cœur vide et cœur plein
                if (icon.classList.contains('far')) {
                    icon.classList.replace('far', 'fas');
                    icon.style.color = '#e74c3c';  // Rouge = favori actif
                    showNotification('Added to wishlist!', 'success');
                } else {
                    icon.classList.replace('fas', 'far');
                    icon.style.color = '';
                    showNotification('Removed from wishlist', 'info');
                }
            }
        });
    });

    /* ============================================================
       7. SÉLECTION DE TAILLE
       Quand on clique sur une taille, elle se surligne
       ============================================================ */
    document.querySelectorAll('.size-chip').forEach(function (chip) {
        chip.addEventListener('click', function () {
            // Récupérer tous les chips du même groupe produit
            const productCard = this.closest('.product-card-demo');
            if (productCard) {
                productCard.querySelectorAll('.size-chip').forEach(function (c) {
                    c.style.background = '';
                    c.style.color = '';
                });
            }

            // Surligner la taille sélectionnée
            this.style.background = '#0d2818';
            this.style.color = '#c9a84c';
        });
    });


    /* ============================================================
       CONSOLE LOG (message pour les développeurs)
       ============================================================ */
    console.log('%c🌿 Grand Koture — Luxury Fashion', 'color: #c9a84c; font-size: 18px; font-weight: bold;');
    console.log('%cBuilt with Django + Bootstrap + Love', 'color: #1a3a2a; font-size: 12px;');

 
});
