"""
===============================================================
FICHIER : store/templatetags/store_extras.py
RÔLE : Filtres de template personnalisés pour l'app store
===============================================================
"""
from django import template

register = template.Library()


@register.filter(name='split')
def split(value, separator=','):
    """
    Découpe une chaîne de texte selon un séparateur.
    Exemple : "S, M, L" devient ['S', 'M', 'L']
    """
    if not value:
        return []
    return [item.strip() for item in value.split(separator) if item.strip()]