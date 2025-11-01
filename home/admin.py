from django.contrib import admin
from .models import Testimonial, ServiceHighlight, CompanyStat

@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ['name', 'company', 'rating', 'is_featured', 'created_at']
    list_filter = ['rating', 'is_featured', 'created_at']
    search_fields = ['name', 'company', 'content']
    list_editable = ['is_featured']

@admin.register(ServiceHighlight)
class ServiceHighlightAdmin(admin.ModelAdmin):
    list_display = ['title', 'icon', 'color', 'link']
    list_editable = ['color']

@admin.register(CompanyStat)
class CompanyStatAdmin(admin.ModelAdmin):
    list_display = ['stat_number', 'stat_label', 'icon']