from django.contrib import admin
from .models import Category, Product
# Register your models here.

class CategoryAdmin(admin.ModelAdmin):
    list_diplay = ('name', 'gender', 'description', 'slug', 'stock','created_at')
    search_fields = ('name', 'gender', 'description', 'slug', 'stock','created_at')

admin.site.register(Category)
admin.site.register(Product)