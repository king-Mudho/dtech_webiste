from django.shortcuts import render, get_object_or_404
from .models import Product, Category

def product_list(request):
    products = Product.objects.filter(in_stock=True)
    categories = Category.objects.all()
    product_type = request.GET.get('type', '')
    category_slug = request.GET.get('category', '')
    
    if product_type and product_type != 'all':
        products = products.filter(product_type=product_type)
    if category_slug:
        products = products.filter(category__slug=category_slug)
    
    product_types = Product.PRODUCT_TYPES
    
    context = {
        'products': products,
        'categories': categories,
        'selected_type': product_type,
        'selected_category': category_slug,
        'product_types': product_types,
    }
    return render(request, 'products/list.html', context)

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    
    # Get related products (same category, excluding current product)
    related_products = Product.objects.filter(
        category=product.category, 
        in_stock=True
    ).exclude(pk=product.pk)[:4]
    
    context = {
        'product': product,
        'related_products': related_products,
    }
    return render(request, 'products/detail.html', context)