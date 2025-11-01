from django.shortcuts import render
from .models import Testimonial, ServiceHighlight

def home(request):
    testimonials = Testimonial.objects.all()[:3]
    highlights = ServiceHighlight.objects.all()[:4]
    
    context = {
        'testimonials': testimonials,
        'highlights': highlights,
    }
    return render(request, 'home/index.html', context)



from django.shortcuts import render

def home(request):
    testimonials = Testimonial.objects.all()  # or however you get them
    context = {
        'company_name': 'Your Company Name',
        'company_phone': '+123456789',
        'testimonials': testimonials,
        'star_range': range(5),  # <-- Add this
    }
    return render(request, 'home/index.html', context)
