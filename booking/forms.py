from django import forms
from .models import BookingRequest

class BookingForm(forms.ModelForm):
    class Meta:
        model = BookingRequest
        fields = [
            'name', 'email', 'phone', 'service_type', 'urgency', 
            'device_type', 'device_brand', 'device_model', 
            'issue_description', 'image', 'preferred_date', 
            'preferred_time', 'address'
        ]
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your Full Name'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'your.email@example.com'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '+1 (555) 123-4567'
            }),
            'service_type': forms.Select(attrs={'class': 'form-control'}),
            'urgency': forms.Select(attrs={'class': 'form-control'}),
            'device_type': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., Laptop, Desktop, Printer'
            }),
            'device_brand': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., Dell, HP, Apple'
            }),
            'device_model': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., MacBook Pro, ThinkPad X1'
            }),
            'issue_description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Please describe the issue in detail...',
                'rows': 5
            }),
            'preferred_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'preferred_time': forms.TimeInput(attrs={
                'class': 'form-control',
                'type': 'time'
            }),
            'address': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Your address for on-site service (if required)',
                'rows': 3
            }),
        }
    
    def clean_phone(self):
        phone = self.cleaned_data.get('phone')
        # Basic phone validation
        if len(phone) < 10:
            raise forms.ValidationError("Please enter a valid phone number.")
        return phone