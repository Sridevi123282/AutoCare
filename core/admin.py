from django.contrib import admin
from .models import Booking


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):

    list_display = (
        'customer_name',
        'phone',
        'vehicle_type',
        'vehicle_number',
        'service',
        'booking_date',
        'status',
    )

    search_fields = (
        'customer_name',
        'phone',
        'vehicle_number',
    )

    list_filter = (
        'service',
        'booking_date',
        'status',
    )

    list_editable = ('status',)

    ordering = ('-created_at',)


