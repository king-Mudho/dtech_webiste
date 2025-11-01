from django.contrib import admin
from .models import SoftwareService, HardwareService

@admin.register(SoftwareService)
class SoftwareServiceAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'price', 'duration']
    list_filter = ['category']
    search_fields = ['name', 'description']

@admin.register(HardwareService)
class HardwareServiceAdmin(admin.ModelAdmin):
    list_display = ['name', 'service_type', 'price_range', 'duration']
    list_filter = ['service_type']
    search_fields = ['name', 'description']