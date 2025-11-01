from django.shortcuts import render
from .models import GalleryImage, GalleryCategory

def gallery_view(request):
    categories = GalleryCategory.objects.all()
    selected_category = request.GET.get('category', '')
    selected_type = request.GET.get('type', '')
    
    images = GalleryImage.objects.all()
    
    if selected_category:
        images = images.filter(category__slug=selected_category)
    if selected_type:
        images = images.filter(image_type=selected_type)
    
    featured_images = GalleryImage.objects.filter(is_featured=True)
    
    context = {
        'images': images,
        'categories': categories,
        'featured_images': featured_images,
        'selected_category': selected_category,
        'selected_type': selected_type,
        'image_types': GalleryImage.IMAGE_TYPES,
    }
    return render(request, 'gallery/gallery.html', context)