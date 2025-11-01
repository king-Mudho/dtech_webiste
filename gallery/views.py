from django.shortcuts import render
from .models import GalleryImage, GalleryCategory

def gallery_view(request):
    # Fetch all categories for the filter dropdown
    categories = GalleryCategory.objects.all()

    # Get selected filters from URL query params
    selected_category = request.GET.get('category', '')
    selected_type = request.GET.get('type', '')

    # Base queryset
    images = GalleryImage.objects.all()

    # Apply filters
    if selected_category:
        images = images.filter(category__slug=selected_category)
    if selected_type:
        images = images.filter(image_type=selected_type)

    # Featured images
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
