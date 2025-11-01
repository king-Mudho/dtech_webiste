from django.db import models

class BookingRequest(models.Model):
    SERVICE_TYPES = [
        ('software_installation', 'Software Installation'),
        ('software_troubleshooting', 'Software Troubleshooting'),
        ('hardware_repair', 'Hardware Repair'),
        ('hardware_upgrade', 'Hardware Upgrade'),
        ('diagnostic', 'System Diagnostic'),
        ('consultation', 'IT Consultation'),
        ('other', 'Other'),
    ]
    
    URGENCY_LEVELS = [
        ('low', 'Low (Within 1 week)'),
        ('medium', 'Medium (Within 3 days)'),
        ('high', 'High (Within 24 hours)'),
        ('emergency', 'Emergency (Immediate)'),
    ]
    
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    service_type = models.CharField(max_length=30, choices=SERVICE_TYPES)
    urgency = models.CharField(max_length=20, choices=URGENCY_LEVELS, default='medium')
    device_type = models.CharField(max_length=100, blank=True, help_text="e.g., Laptop, Desktop, etc.")
    device_brand = models.CharField(max_length=100, blank=True)
    device_model = models.CharField(max_length=100, blank=True)
    issue_description = models.TextField()
    image = models.ImageField(upload_to='booking_issues/', blank=True, null=True, help_text="Upload image of the issue if applicable")
    preferred_date = models.DateField(blank=True, null=True)
    preferred_time = models.TimeField(blank=True, null=True)
    address = models.TextField(blank=True, help_text="Your address for on-site service")
    created_at = models.DateTimeField(auto_now_add=True)
    is_resolved = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.name} - {self.get_service_type_display()}"