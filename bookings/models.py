from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator

# Create your models here.


class Booking(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('rejected', 'Rejected'),
        ('cancelled', 'Cancelled'),
    ]

    user = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name='bookings')
    table = models.ForeignKey(
        'Table', on_delete=models.SET_NULL, null=True, blank=True, related_name='bookings')
    booking_datetime = models.DateTimeField()
    # DEF-02 (M3): at least one guest. `PositiveIntegerField` allows 0;
    # `MinValueValidator(1)` enforces on forms/admin/`full_clean`,
    # and the `booking_guests_min_1` CHECK constraint enforces at DB level.
    number_of_guests = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    status = models.CharField(
        max_length=10, choices=STATUS_CHOICES, default='pending')
    special_requests = models.TextField(blank=True)

    class Meta:
        constraints = [
            models.CheckConstraint(
                check=models.Q(number_of_guests__gte=1),
                name='booking_guests_min_1',
            ),
        ]

    def __str__(self):
        return f"Booking for {self.user} on {self.booking_datetime}"


class Table(models.Model):
    table_number = models.CharField(max_length=10, unique=True)
    capacity = models.PositiveIntegerField()

    def __str__(self):
        return f"Table {self.table_number} (Capacity: {self.capacity})"


class WaitingList(models.Model):
    STATUS_CHOICES = [
        ('waiting', 'Waiting'),
        ('offered', 'Offered'),
        ('fulfilled', 'Fulfilled'),
        ('cancelled', 'Cancelled'),
    ]

    user = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name='waiting_list_entries')
    booking_datetime = models.DateTimeField()
    number_of_guests = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    status = models.CharField(
        max_length=10, choices=STATUS_CHOICES, default='waiting')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at']
        constraints = [
            models.UniqueConstraint(
                fields=['user', 'booking_datetime', 'number_of_guests'],
                name='unique_waiting_entry_per_user_slot',
            ),
        ]

    def __str__(self):
        return f"WaitingList for {self.user} on {self.booking_datetime} ({self.status})"
