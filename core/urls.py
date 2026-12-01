from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('booking/', views.booking, name='booking'),
    path('my-bookings/', views.my_bookings, name='my_bookings'),
    path('edit-booking/<int:id>/', views.edit_booking, name='edit_booking'),
    path('delete-booking/<int:id>/', views.delete_booking, name='delete_booking'),
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('update-booking-status/<int:id>/', views.update_booking_status, name='update_booking_status'),
]
