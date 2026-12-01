import json
from django.contrib.auth import get_user_model
from django.db import transaction
from django.utils.dateparse import parse_datetime, parse_date
from core.models import Booking

backup_file = "data_backup.json"

with open(backup_file, encoding="utf-16") as f:
    data = json.load(f)

User = get_user_model()

old_users = {
    item["pk"]: item["fields"]["username"]
    for item in data
    if item["model"] == "auth.user"
}

booking_records = [
    item for item in data
    if item["model"] == "core.booking"
]

imported = 0
skipped = 0

with transaction.atomic():
    for item in booking_records:
        fields = item["fields"]

        username = old_users.get(fields["user"]) if fields["user"] else None
        user = User.objects.get(username=username) if username else None

        values = {
            "user": user,
            "customer_name": fields["customer_name"],
            "phone": fields["phone"],
            "vehicle_type": fields["vehicle_type"],
            "vehicle_number": fields["vehicle_number"],
            "service": fields["service"],
            "booking_date": parse_date(fields["booking_date"]),
            "status": fields["status"],
            "created_at": parse_datetime(fields["created_at"]),
        }

        if Booking.objects.filter(**values).exists():
            skipped += 1
            continue

        Booking.objects.create(**values)
        imported += 1

print("Imported:", imported)
print("Skipped:", skipped)
print("Total bookings now:", Booking.objects.count())
