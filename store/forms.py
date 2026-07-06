"""
===============================================================
FICHIER : store/forms.py
RÔLE : Formulaires personnalisés pour l'inscription
===============================================================
"""
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django import forms

class CustomRegisterForm(UserCreationForm):
    """
    Étend le formulaire de base de Django pour inclure
    prénom, nom et email — pas pris en charge par défaut.
    """
    first_name = forms.CharField(max_length=150, required=False)
    last_name = forms.CharField(max_length=150, required=False)
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password1', 'password2']

    def save(self, commit=True):
        # Sauvegarde l'utilisateur normalement (username + password)
        user = super().save(commit=False)
        # Ajoute les champs supplémentaires avant l'enregistrement final
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
        return user