from django.db import models

class SoftwareService(models.Model):
    SERVICE_CATEGORIES = [
        ('installation', 'Installation & Setup'),
        ('security', 'Security & Maintenance'),
        ('academic', 'Academic & Productivity'),
        ('design', 'Design & Creative'),
        ('troubleshooting', 'Digital Support & Troubleshooting'),
    ]
    
    name = models.CharField(max_length=200)
    category = models.CharField(max_length=50, choices=SERVICE_CATEGORIES)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    duration = models.CharField(max_length=50)
    icon = models.CharField(max_length=50)
    
    def __str__(self):
        return self.name

class HardwareService(models.Model):
    SERVICE_TYPES = [
        ('repair', 'Repairs'),
        ('upgrade', 'Upgrades'),
        ('diagnostic', 'Diagnostics & Troubleshooting'),
    ]
    
    name = models.CharField(max_length=200)
    service_type = models.CharField(max_length=50, choices=SERVICE_TYPES)
    description = models.TextField()
    price_range = models.CharField(max_length=100)
    duration = models.CharField(max_length=50)
    image = models.ImageField(upload_to='hardware_services/', blank=True, null=True)
    
    def __str__(self):
        return self.name