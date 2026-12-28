"""
Shared booking services for the restaurant booking application.

This module centralises table-availability and seat-assignment logic that was
previously duplicated across create_booking, update_booking, join_waiting_list
and process_seat_freed. Centralising it reduces duplication (preventive
maintenance) and guarantees consistent behaviour across all entry points.
"""
from django.db import transaction
from django.utils import timezone

from bookings.models import Booking, Table, WaitingList


def find_available_table(number_of_guests, booking_datetime, exclude_booking=None):
    """
    Return the first Table that can accommodate the party at the given datetime.

    Rules:
      - Table capacity must be >= number_of_guests.
      - No non-cancelled booking already exists for that table at that datetime.
      - Optionally exclude a specific booking (used when updating a booking so
        the table currently assigned to it is not considered "taken").

    Returns a Table instance or None if no table is available.
    """
    booking_date = booking_datetime.date()
    booking_time = booking_datetime.time()

    queryset = Table.objects.filter(capacity__gte=number_of_guests)

    for table in queryset:
        # Check for a conflicting non-cancelled booking at this date/time.
        conflict_qs = Booking.objects.filter(
            table=table,
            booking_datetime__date=booking_date,
            booking_datetime__time=booking_time,
        ).exclude(status="cancelled")

        if exclude_booking is not None:
            conflict_qs = conflict_qs.exclude(pk=exclude_booking.pk)

        if not conflict_qs.exists():
            return table

    return None


@transaction.atomic()
def promote_first_eligible_waiting_user(booking_datetime, freed_table):
    """
    When a seat becomes available (booking cancelled/withdrawn or table added),
    offer it to the first eligible waiting user.

    Process (FIFO by created_at):
      1. Find waiting entries for this datetime ordered by created_at.
      2. Skip entries whose party size exceeds the freed table capacity.
      3. Skip entries if the table is already booked at that time (double-booking guard).
      4. Set the first eligible entry status to 'offered' (seat offered, awaiting user confirmation).
      5. Return the offered WaitingList entry, or None if no eligible entry.

    Notes:
      - We intentionally set status='offered' rather than creating a Booking
        immediately. The user must confirm (accept the offer) before a Booking
        is created, giving them explicit control.
      - All changes occur inside a single transaction for atomicity.
    """
    booking_date = booking_datetime.date()
    booking_time = booking_datetime.time()

    waiting_entries = WaitingList.objects.filter(
        booking_datetime__date=booking_date,
        booking_datetime__time=booking_time,
        status="waiting",
    ).order_by("created_at")

    for entry in waiting_entries:
        # Eligibility: party size must fit the freed table.
        if entry.number_of_guests > freed_table.capacity:
            continue

        # Double-booking guard: table must be free at this datetime.
        existing_booking = Booking.objects.filter(
            table=freed_table,
            booking_datetime__date=booking_date,
            booking_datetime__time=booking_time,
        ).exclude(status="cancelled").exists()

        if existing_booking:
            continue

        # Offer the seat to this user.
        entry.status = "offered"
        entry.save(update_fields=["status"])
        return entry

    return None


def accept_offer(entry):
    """
    Convert an 'offered' waiting-list entry into a confirmed Booking.

    Rules:
      - Entry must be in 'offered' status.
      - The freed table must still be available at the entry's datetime.
      - Party size must fit the table.
      - Creates a Booking with status='pending' and marks entry as 'fulfilled'.

    Returns the created Booking, or raises ValueError if the offer cannot be
    accepted (e.g., seat already taken, entry not offered).
    """
    if entry.status != "offered":
        raise ValueError("Only offered waiting-list entries can be accepted.")

    booking_datetime = entry.booking_datetime
    number_of_guests = entry.number_of_guests

    # Find an available table that fits the party (not necessarily the same
    # table that was originally freed — any eligible table works).
    table = find_available_table(number_of_guests, booking_datetime)
    if table is None:
        raise ValueError("No table is currently available for this offer.")

    with transaction.atomic():
        booking = Booking.objects.create(
            user=entry.user,
            table=table,
            booking_datetime=booking_datetime,
            number_of_guests=number_of_guests,
            status="pending",
        )
        entry.status = "fulfilled"
        entry.save(update_fields=["status"])
        return booking
