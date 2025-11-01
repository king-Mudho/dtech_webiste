from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import BookingForm

def booking_view(request):
    if request.method == 'POST':
        form = BookingForm(request.POST, request.FILES)
        if form.is_valid():
            booking = form.save()
            messages.success(
                request, 
                f'Thank you {booking.name}! Your booking request has been received. '
                f'We will contact you within 24 hours to confirm your appointment.'
            )
            return redirect('booking')
    else:
        form = BookingForm()
    
    context = {
        'form': form,
    }
    return render(request, 'booking/booking.html', context)