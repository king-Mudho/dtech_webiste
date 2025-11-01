from django.shortcuts import render
from .models import SoftwareService, HardwareService

def software_services(request):
    services = SoftwareService.objects.all()
    categories = SoftwareService.SERVICE_CATEGORIES
    
    # Group services by category for template
    services_by_category = {}
    for category_code, category_name in categories:
        services_by_category[category_code] = services.filter(category=category_code)
    
    context = {
        'services': services,
        'categories': categories,
        'services_by_category': services_by_category,
    }
    return render(request, 'services/software.html', context)

def hardware_services(request):
    services = HardwareService.objects.all()
    service_types = HardwareService.SERVICE_TYPES
    
    context = {
        'services': services,
        'service_types': service_types,
    }
    return render(request, 'services/hardware.html', context)