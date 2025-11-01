
from django.urls import path
from . import views

urlpatterns = [
    path('software/', views.software_services, name='software_services'),
    path('hardware/', views.hardware_services, name='hardware_services'),
]