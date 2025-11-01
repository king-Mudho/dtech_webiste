from django.db import models

class ContactSubmission(models.Model):
    SERVICE_CHOICES = [
        ('software', 'Software Services'),
        ('hardware', 'Hardware Services'),
        ('product', 'Product Inquiry'),
        ('general', 'General Inquiry'),
    ]
    
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    service_type = models.CharField(max_length=20, choices=SERVICE_CHOICES)
    message = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.name} - {self.service_type}"