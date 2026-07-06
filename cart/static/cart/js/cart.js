/* ===============================================================
   FICHIER : cart/static/cart/js/cart.js
   RÔLE : Ajouter/retirer/modifier un produit du panier sans recharger la page
   =============================================================== */

document.addEventListener('DOMContentLoaded', function () {

  // ---------- FONCTIONS UTILITAIRES ----------

  function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
      const cookies = document.cookie.split(';');
      for (let i = 0; i < cookies.length; i++) {
        const cookie = cookies[i].trim();
        if (cookie.substring(0, name.length + 1) === (name + '=')) {
          cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
          break;
        }
      }
    }
    return cookieValue;
  }

  function showCartNotification(message) {
    const toast = document.createElement('div');
    toast.className = 'cart-toast';
    toast.textContent = message;
    document.body.appendChild(toast);

    setTimeout(function () { toast.classList.add('show'); }, 10);
    setTimeout(function () {
      toast.classList.remove('show');
      setTimeout(function () { toast.remove(); }, 300);
    }, 2500);
  }

  function updateCartBadge(count) {
    const badge = document.querySelector('.cart-badge');
    if (badge) badge.textContent = count;
  }

  function updateCartTotals(data) {
    document.querySelectorAll('.cart-total-price').forEach(function (el) {
      el.textContent = '$' + data.cart_total_price;
    });
    document.querySelectorAll('.cart-grand-total').forEach(function (el) {
      el.textContent = '$' + parseFloat(data.cart_total_price).toFixed(2);
    });
    document.querySelectorAll('.cart-total-items').forEach(function (el) {
      el.textContent = data.cart_total_items;
    });
    updateCartBadge(data.cart_total_items);
  }

  // ---------- AJOUT AU PANIER ----------

  document.querySelectorAll('.add-to-cart-btn').forEach(function (button) {
    button.addEventListener('click', function () {
      const url = button.dataset.addUrl;
      const csrftoken = getCookie('csrftoken');

      fetch(url, {
        method: 'POST',
        headers: {
          'X-CSRFToken': csrftoken,
          'X-Requested-With': 'XMLHttpRequest',
        },
        body: new URLSearchParams({
          quantity: 1,
          size: button.dataset.size || '',
        }),
      })
        .then(function (response) {
          if (response.status === 403 || response.redirected) {
            window.location.href = '/login/?next=' + window.location.pathname;
            return null;
          }
          return response.json();
        })
        .then(function (data) {
          if (data && data.success) {
            showCartNotification(data.message);
            updateCartBadge(data.cart_total_items);
          }
        })
        .catch(function (error) {
          console.error('Erreur lors de l\'ajout au panier :', error);
        });
    });
  });

  // ---------- SUPPRESSION D'UN ARTICLE DU PANIER ----------

  document.querySelectorAll('.remove-from-cart-btn').forEach(function (button) {
    button.addEventListener('click', function () {
      const url = button.dataset.removeUrl;
      const csrftoken = getCookie('csrftoken');
      const row = button.closest('.cart-item-row');

      fetch(url, {
        method: 'POST',
        headers: {
          'X-CSRFToken': csrftoken,
          'X-Requested-With': 'XMLHttpRequest',
        },
      })
        .then(function (response) { return response.json(); })
        .then(function (data) {
          if (data && data.success) {
            if (row) row.remove();
            updateCartTotals(data);

            if (data.cart_total_items === 0) {
              window.location.reload();
            }
          }
        })
        .catch(function (error) {
          console.error('Erreur lors de la suppression :', error);
        });
    });
  });

  // ---------- MISE À JOUR DE QUANTITÉ (boutons +/- et saisie directe) ----------

  function sendQuantityUpdate(itemId, newQty, updateUrl) {
    const csrftoken = getCookie('csrftoken');

    fetch(updateUrl, {
      method: 'POST',
      headers: {
        'X-CSRFToken': csrftoken,
        'X-Requested-With': 'XMLHttpRequest',
      },
      body: new URLSearchParams({ quantity: newQty }),
    })
      .then(function (response) { return response.json(); })
      .then(function (data) {
        if (!data.success) return;

        const row = document.querySelector(`.cart-item-row[data-item-id="${itemId}"]`);

        if (data.removed) {
          if (row) row.remove();
        } else if (row) {
          const subtotalEl = row.querySelector('.item-subtotal');
          if (subtotalEl) subtotalEl.textContent = '$' + data.item_subtotal;

          const qtyInput = row.querySelector('.qty-input');
          if (qtyInput) qtyInput.value = newQty;
        }

        updateCartTotals(data);

        if (data.cart_total_items === 0) {
          window.location.reload();
        }
      })
      .catch(function (error) {
        console.error('Erreur mise à jour quantité :', error);
      });
  }

  // Boutons "-"
  document.querySelectorAll('.qty-decrease-btn').forEach(function (btn) {
    btn.addEventListener('click', function () {
      const itemId = btn.dataset.itemId;
      const row = document.querySelector(`.cart-item-row[data-item-id="${itemId}"]`);
      const input = row.querySelector('.qty-input');
      const newQty = Math.max(0, parseInt(input.value) - 1);
      sendQuantityUpdate(itemId, newQty, btn.dataset.updateUrl);
    });
  });

  // Boutons "+"
  document.querySelectorAll('.qty-increase-btn').forEach(function (btn) {
    btn.addEventListener('click', function () {
      const itemId = btn.dataset.itemId;
      const row = document.querySelector(`.cart-item-row[data-item-id="${itemId}"]`);
      const input = row.querySelector('.qty-input');
      const newQty = parseInt(input.value) + 1;
      sendQuantityUpdate(itemId, newQty, btn.dataset.updateUrl);
    });
  });

  // Saisie directe dans le champ quantité
  document.querySelectorAll('.qty-input').forEach(function (input) {
    input.addEventListener('change', function () {
      const itemId = input.dataset.itemId;
      const newQty = Math.max(0, parseInt(input.value) || 1);
      sendQuantityUpdate(itemId, newQty, input.dataset.updateUrl);
    });
  });

});