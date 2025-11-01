from django.db import models
from django.conf import settings
import os


class GalleryCategory(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)
    
    class Meta:
        verbose_name_plural = "Gallery Categories"
    
    def __str__(self):
        return self.name


class GalleryImage(models.Model):
    IMAGE_TYPES = [
        ('before_after', 'Before & After'),
        ('repair', 'Repair Work'),
        ('setup', 'System Setup'),
        ('software', 'Software Projects'),
        ('hardware', 'Hardware Projects'),
    ]
    
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    
    # 👇 Add a default placeholder image
    image = models.ImageField(
        upload_to='gallery/',
        default='gallery/default.jpg',  # ← make sure this file exists in your MEDIA folder
        blank=True,
        null=True
    )
    
    category = models.ForeignKey(GalleryCategory, on_delete=models.CASCADE)
    image_type = models.CharField(max_length=20, choices=IMAGE_TYPES)
    before_image = models.ImageField(upload_to='gallery/before_after/', blank=True, null=True)
    after_image = models.ImageField(upload_to='gallery/before_after/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    is_featured = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title

    # ✅ Safe fallback property for use in templates
    @property
    def image_url(self):
        """Safely return an image URL or a default placeholder."""
        try:
            if self.image and hasattr(self.image, 'url'):
                return self.image.url
        except ValueError:
            pass
        return os.path.join(settings.MEDIA_URL, 'gallery/default.jpg')
