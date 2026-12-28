from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone

from .models import Booking, Table, WaitingList
from .services import (
    find_available_table,
    promote_first_eligible_waiting_user,
    accept_offer,
)
from website.forms import BookingForm


# ----------------------------------------------------------------------
# Booking CRUD
# ----------------------------------------------------------------------

@login_required
def create_booking(request):
    """
    Create a new booking for the authenticated user.

    Uses the shared find_available_table() service so table-availability
    logic is defined in exactly one place (preventive maintenance).
    """
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.booking_datetime = form.cleaned_data['booking_datetime']
            booking.user = request.user

            number_of_guests = form.cleaned_data['number_of_guests']
            booking_datetime = booking.booking_datetime

            # Delegated to shared service (no inline SQL duplication)
            available_table = find_available_table(
                number_of_guests, booking_datetime
            )

            if not available_table:
                messages.error(
                    request,
                    "No table available for the selected date, time, and number of guests."
                )
                return render(
                    request,
                    'bookings/booking_form.html',
                    {'form': form, 'booking': None},
                )

            booking.table = available_table
            booking.save()
            messages.success(request, "Booking created successfully!")
            return redirect('booking_list')
        else:
            messages.error(request, "There was a problem with your booking.")
    else:
        form = BookingForm()
    return render(request, 'bookings/booking_form.html', {'form': form, 'booking': None})


@login_required
def update_booking(request, pk):
    """
    Update an existing booking owned by the authenticated user.

    Prevents editing cancelled bookings and re-validates table availability
    via the shared service.
    """
    booking = get_object_or_404(Booking, pk=pk, user=request.user)

    if booking.status == 'cancelled':
        messages.error(request, "Cannot edit a cancelled booking.")
        return redirect('booking_list')

    if request.method == 'POST':
        form = BookingForm(request.POST, instance=booking)
        if form.is_valid():
            booking.booking_datetime = form.cleaned_data['booking_datetime']
            booking.number_of_guests = form.cleaned_data['number_of_guests']
            booking.special_requests = form.cleaned_data['special_requests']
            booking.status = 'pending'  # reset status after edit

            number_of_guests = form.cleaned_data['number_of_guests']
            booking_datetime = booking.booking_datetime

            # Delegated to shared service (exclude current booking from conflict check)
            available_table = find_available_table(
                number_of_guests, booking_datetime, exclude_booking=booking
            )

            if not available_table:
                messages.error(
                    request,
                    "No table available for the selected date, time, and number of guests."
                )
                return render(
                    request,
                    'bookings/booking_form.html',
                    {'form': form, 'booking': booking},
                )

            booking.table = available_table
            booking.save()
            messages.success(request, "Booking updated successfully!")
            return redirect('booking_list')
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = BookingForm(instance=booking)

    return render(request, 'bookings/booking_form.html', {'form': form, 'booking': booking})


@login_required
def cancel_booking(request, pk):
    """
    Cancel a booking (POST only, CSRF protected).

    When a booking is cancelled, the freed seat is offered to the first
    eligible waiting-list user (status set to 'offered', awaiting confirmation).
    """
    booking = get_object_or_404(Booking, pk=pk, user=request.user)

    if request.method == 'POST':
        booking_datetime = booking.booking_datetime
        table = booking.table
        booking.status = 'cancelled'
        booking.save()

        # Offer freed seat to first eligible waiting user (OFFERED status)
        if table:
            promoted_entry = promote_first_eligible_waiting_user(
                booking_datetime, table
            )
            if promoted_entry:
                messages.info(
                    request,
                    f"A seat has been offered to {promoted_entry.user.username} "
                    f"(waiting list). They must confirm to claim it."
                )

        messages.success(request, "Booking cancelled successfully.")
        return redirect('profile')
    return render(request, 'bookings/booking_cancel_confirm.html', {'booking': booking})


@login_required
def booking_list(request):
    """Display the authenticated user's bookings."""
    bookings = Booking.objects.filter(user=request.user)
    return render(request, 'bookings/booking_list.html', {'bookings': bookings})


# ----------------------------------------------------------------------
# Waiting List
# ----------------------------------------------------------------------

@login_required
def join_waiting_list(request):
    """
    Allow authenticated user to join the waiting list when no table is available.

    AC1: Only authenticated users.
    AC2: Join allowed only when no table is available.
    AC3: Validation via BookingForm (guests >= 1, future datetime, etc.).
    AC4: No duplicate waiting entries for same user + slot + party size.
    AC5: Entry created with status='waiting'.
    """
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking_datetime = form.cleaned_data['booking_datetime']
            number_of_guests = form.cleaned_data['number_of_guests']

            # AC2: If a table IS available, user should book directly instead.
            available_table = find_available_table(number_of_guests, booking_datetime)
            if available_table:
                messages.error(
                    request,
                    "A table is available for this time. Please make a booking instead of joining the waiting list."
                )
                return render(
                    request,
                    'bookings/booking_form.html',
                    {'form': form, 'booking': None},
                )

            # AC4: No duplicate active waiting entry for same user/slot/size.
            existing_entry = WaitingList.objects.filter(
                user=request.user,
                booking_datetime=booking_datetime,
                number_of_guests=number_of_guests,
                status='waiting',
            ).exists()

            if existing_entry:
                messages.error(
                    request,
                    "You already have a waiting list entry for this date, time, and party size."
                )
                return render(
                    request,
                    'bookings/booking_form.html',
                    {'form': form, 'booking': None},
                )

            # AC5: Create waiting list entry with status='waiting'.
            WaitingList.objects.create(
                user=request.user,
                booking_datetime=booking_datetime,
                number_of_guests=number_of_guests,
                status='waiting',
            )
            messages.success(
                request,
                "You have been added to the waiting list. We will notify you if a table becomes available."
            )
            return redirect('booking_list')
        else:
            messages.error(request, "There was a problem with your request.")
    else:
        form = BookingForm()

    return render(
        request,
        'bookings/booking_form.html',
        {'form': form, 'booking': None, 'waiting_list': True},
    )


@login_required
def accept_waiting_offer(request, pk):
    """
    Allow an authenticated user to accept an offered waiting-list seat.

    Converts an 'offered' WaitingList entry into a confirmed Booking
    (status='pending'). The user must own the entry and it must be 'offered'.
    """
    entry = get_object_or_404(WaitingList, pk=pk, user=request.user)

    if entry.status != 'offered':
        messages.error(
            request,
            "This waiting-list entry is not currently offered for acceptance."
        )
        return redirect('waiting_list')

    try:
        booking = accept_offer(entry)
        messages.success(
            request,
            f"You have accepted the offered seat! Booking created for "
            f"{booking.booking_datetime.strftime('%Y-%m-%d %H:%M')} "
            f"({booking.number_of_guests} guest(s))."
        )
    except ValueError as exc:
        messages.error(request, str(exc))

    return redirect('booking_list')


@login_required
def leave_waiting_list(request, pk):
    """
    Allow user to leave/withdraw from the waiting list (own entry only).

    Supports withdrawing from both 'waiting' and 'offered' entries.
    """
    entry = get_object_or_404(WaitingList, pk=pk, user=request.user)

    if entry.status not in ('waiting', 'offered'):
        messages.error(
            request,
            "Cannot leave a waiting list entry that is no longer active."
        )
        return redirect('booking_list')

    entry.status = 'cancelled'
    entry.save()
    messages.success(request, "You have left the waiting list.")
    return redirect('booking_list')


@login_required
def waiting_list_view(request):
    """Display the authenticated user's waiting-list entries."""
    entries = WaitingList.objects.filter(user=request.user).order_by('created_at')
    return render(request, 'bookings/waiting_list.html', {'entries': entries})


# ----------------------------------------------------------------------
# Internal helper (kept for backward compatibility with tests / other callers)
# ----------------------------------------------------------------------

def process_seat_freed(booking_datetime, freed_table):
    """
    Backward-compatible wrapper around promote_first_eligible_waiting_user().

    Returns True if a seat was offered to a waiting user, False otherwise.
    """
    entry = promote_first_eligible_waiting_user(booking_datetime, freed_table)
    return entry is not None
