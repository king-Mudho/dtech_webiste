from django.contrib import admin
from .models import Category, Product

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'product_type', 'category', 'price', 'in_stock']
    list_filter = ['product_type', 'category', 'in_stock']
    search_fields = ['name', 'description']
    list_editable = ['price', 'in_stock']