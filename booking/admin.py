from django.contrib import admin
from .models import BookingRequest

@admin.register(BookingRequest)
class BookingRequestAdmin(admin.ModelAdmin):
    list_display = ['name', 'service_type', 'urgency', 'created_at', 'is_resolved']
    list_filter = ['service_type', 'urgency', 'is_resolved', 'created_at']
    search_fields = ['name', 'email', 'phone', 'issue_description']
    list_editable = ['is_resolved']
    readonly_fields = ['created_at']
    date_hierarchy = 'created_at'
    
    fieldsets = (
        ('Contact Information', {
            'fields': ('name', 'email', 'phone', 'address')
        }),
        ('Service Details', {
            'fields': ('service_type', 'urgency', 'issue_description')
        }),
        ('Device Information', {
            'fields': ('device_type', 'device_brand', 'device_model', 'image')
        }),
        ('Appointment Preferences', {
            'fields': ('preferred_date', 'preferred_time')
        }),
        ('Status', {
            'fields': ('is_resolved', 'created_at')
        }),
    )