from django.shortcuts import render, redirect
from .models import Booking
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.views.decorators.http import require_POST
from django.shortcuts import get_object_or_404
from django.core.paginator import Paginator

def home(request):
    return render(request, 'home.html')
@login_required
def booking(request):
    if request.method == 'POST':
        Booking.objects.create(
            user=request.user,
            customer_name=request.POST.get('customer_name'),
            phone=request.POST.get('phone'),
            vehicle_type=request.POST.get('vehicle_type'),
            vehicle_number=request.POST.get('vehicle_number'),
            service=request.POST.get('service'),
            booking_date=request.POST.get('booking_date')
        )
        return render(request, 'booking.html', {
            'success': 'Your booking was submitted successfully!'
        })

    return render(request, 'booking.html')

@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(user=request.user)

    return render(request, 'my_bookings.html', {
        'bookings': bookings
    })
def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')

    else:
        form = UserCreationForm()

    return render(request, 'register.html', {
        'form': form
    }) 
def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = AuthenticationForm()

    return render(request, 'login.html', {
        'form': form
    })
def user_logout(request):
    logout(request)
    return redirect('home')

@login_required
def edit_booking(request, id):
    booking = get_object_or_404(Booking, id=id, user=request.user)

    if request.method == 'POST':
        booking.customer_name = request.POST.get('customer_name')
        booking.phone = request.POST.get('phone')
        booking.vehicle_type = request.POST.get('vehicle_type')
        booking.vehicle_number = request.POST.get('vehicle_number')
        booking.service = request.POST.get('service')
        booking.booking_date = request.POST.get('booking_date')

        booking.save()

        return redirect('my_bookings')

    return render(request, 'edit_booking.html', {
        'booking': booking
    })

@login_required
def delete_booking(request, id):
    booking = get_object_or_404(Booking, id=id, user=request.user)

    if request.method == 'POST':
        booking.delete()
        return redirect('my_bookings')

    return render(request, 'delete_booking.html', {
        'booking': booking
    })



@staff_member_required
def admin_dashboard(request):
    bookings = Booking.objects.all().order_by('-created_at')

    search_query = request.GET.get('search', '')
    booking_date = request.GET.get('booking_date', '')

    # Search by customer, phone or vehicle number
    if search_query:
        bookings = bookings.filter(
            customer_name__icontains=search_query
        ) | bookings.filter(
            phone__icontains=search_query
        ) | bookings.filter(
            vehicle_number__icontains=search_query
        )

    # Filter by booking date
    if booking_date:
        bookings = bookings.filter(booking_date=booking_date)
        # Pagination
    paginator = Paginator(bookings, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    total_bookings = Booking.objects.count()
    pending_bookings = Booking.objects.filter(status='Pending').count()
    confirmed_bookings = Booking.objects.filter(status='Confirmed').count()
    completed_bookings = Booking.objects.filter(status='Completed').count()

    return render(request, 'admin_dashboard.html', {
        'bookings': page_obj,
        'page_obj': page_obj,
        'total_bookings': total_bookings,
        'pending_bookings': pending_bookings,
        'confirmed_bookings': confirmed_bookings,
        'completed_bookings': completed_bookings,
        'search_query': search_query,
        'booking_date': booking_date,
    })

@staff_member_required
@require_POST
def update_booking_status(request, id):
    booking = Booking.objects.get(id=id)

    new_status = request.POST.get('status')

    valid_statuses = ['Pending', 'Confirmed', 'Completed', 'Cancelled']

    if new_status in valid_statuses:
        booking.status = new_status
        booking.save()

    return redirect('admin_dashboard')    


