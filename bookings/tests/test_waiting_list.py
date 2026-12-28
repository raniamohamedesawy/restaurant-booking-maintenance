from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from bookings.models import Booking, Table, WaitingList
from datetime import datetime, time, timedelta
from django.utils import timezone


class TestWaitingList(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username='testuser', password='password')
        self.table = Table.objects.create(table_number='A1', capacity=4)
        self.table_big = Table.objects.create(table_number='B1', capacity=8)

        # FIX: Use tomorrow at 19:00 (within opening hours, guaranteed valid time choice).
        # This avoids the test being dependent on the current clock time, which could
        # produce a future_datetime outside the 12:00–22:00 booking_time choices range.
        tomorrow = timezone.localdate() + timedelta(days=1)
        self.future_datetime = timezone.make_aware(
            datetime.combine(tomorrow, time(19, 0)),
            timezone.get_current_timezone()
        )

    def _occupy_all_tables(self, booking_datetime):
        """Helper: book all tables at the given datetime so no table is available."""
        Booking.objects.create(
            user=self.user,
            table=self.table,
            booking_datetime=booking_datetime,
            number_of_guests=4,
            status='pending'
        )
        Booking.objects.create(
            user=self.user,
            table=self.table_big,
            booking_datetime=booking_datetime,
            number_of_guests=8,
            status='pending'
        )

    def _post_join(self, booking_datetime=None, number_of_guests=2, special_requests=''):
        """Helper: POST to join waiting list."""
        if booking_datetime is None:
            booking_datetime = self.future_datetime
        url = reverse('join_waiting_list')
        return self.client.post(url, {
            'booking_date': booking_datetime.strftime('%Y-%m-%d'),
            'booking_time': booking_datetime.strftime('%H:%M'),
            'number_of_guests': number_of_guests,
            'special_requests': special_requests,
        })

    # --- AC1: Only authenticated users can join waiting list ---
    def test_join_waiting_list_requires_login(self):
        url = reverse('join_waiting_list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 302)  # redirect to login

    # --- AC2: Join allowed only when no table is available ---
    def test_join_waiting_list_when_table_available(self):
        """If a table is available, user should book directly, not join waiting list."""
        self.client.login(username='testuser', password='password')
        response = self._post_join()
        # Should NOT create a waiting list entry since table is available
        self.assertEqual(WaitingList.objects.count(), 0)
        self.assertEqual(response.status_code, 200)

    def test_join_waiting_list_when_no_table_available(self):
        """When ALL tables are occupied, user CAN join waiting list."""
        self.client.login(username='testuser', password='password')
        self._occupy_all_tables(self.future_datetime)
        response = self._post_join()
        # Should create a waiting list entry
        self.assertEqual(WaitingList.objects.count(), 1)
        entry = WaitingList.objects.first()
        self.assertEqual(entry.status, 'waiting')
        self.assertEqual(entry.user, self.user)

    # --- AC3: Validation - guests >= 1 ---
    def test_join_waiting_list_zero_guests_rejected(self):
        self.client.login(username='testuser', password='password')
        self._occupy_all_tables(self.future_datetime)
        url = reverse('join_waiting_list')
        response = self.client.post(url, {
            'booking_date': self.future_datetime.strftime('%Y-%m-%d'),
            'booking_time': self.future_datetime.strftime('%H:%M'),
            'number_of_guests': 0,
            'special_requests': '',
        })
        self.assertEqual(WaitingList.objects.count(), 0)
        self.assertEqual(response.status_code, 200)  # form re-rendered with errors

    # --- AC4: No duplicate waiting-list entries ---
    def test_join_waiting_list_no_duplicate(self):
        """Same user + same slot + same party size cannot have two active waiting entries."""
        self.client.login(username='testuser', password='password')
        self._occupy_all_tables(self.future_datetime)

        # First join
        self._post_join()
        # Try to join again with same details
        self._post_join()

        # Should only have 1 waiting entry (no duplicate)
        waiting_entries = WaitingList.objects.filter(
            user=self.user,
            booking_datetime=self.future_datetime,
            number_of_guests=2,
            status='waiting'
        )
        self.assertEqual(waiting_entries.count(), 1)

    # --- AC5: Entry created with correct fields ---
    def test_waiting_list_entry_fields(self):
        self.client.login(username='testuser', password='password')
        self._occupy_all_tables(self.future_datetime)

        self._post_join()

        entry = WaitingList.objects.get(user=self.user)
        self.assertEqual(entry.user, self.user)
        self.assertEqual(entry.number_of_guests, 2)
        self.assertEqual(entry.status, 'waiting')
        self.assertIsNotNone(entry.created_at)

    # --- AC6: FIFO ordering ---
    def test_waiting_list_fifo_ordering(self):
        """Entries should be ordered by created_at (FIFO)."""
        user2 = User.objects.create_user(username='user2', password='password')
        self._occupy_all_tables(self.future_datetime)

        self.client.login(username='testuser', password='password')
        self._post_join()

        self.client.login(username='user2', password='password')
        self._post_join()

        entries = WaitingList.objects.filter(
            booking_datetime=self.future_datetime,
            status='waiting'
        ).order_by('created_at')
        self.assertEqual(entries.count(), 2)
        self.assertEqual(entries[0].user, self.user)  # First in, first out
        self.assertEqual(entries[1].user, user2)

    # --- AC7 & AC8: Seat freed -> first eligible user gets OFFERED, then can accept ---
    def test_seat_freed_offers_waiting_to_first_eligible(self):
        """When a booking is cancelled, first eligible waiting user gets an OFFER (not auto-confirmed)."""
        user2 = User.objects.create_user(username='user2', password='password')
        self._occupy_all_tables(self.future_datetime)

        # User2 joins waiting list (all tables occupied)
        self.client.login(username='user2', password='password')
        self._post_join()

        # Now cancel one of the user's bookings to free a table
        self.client.login(username='testuser', password='password')
        booking_to_cancel = Booking.objects.get(user=self.user, table=self.table)
        cancel_url = reverse('cancel_booking', kwargs={'pk': booking_to_cancel.pk})
        self.client.post(cancel_url)

        # Check: waiting entry should be 'offered' (not auto-confirmed)
        entry = WaitingList.objects.get(user=user2)
        self.assertEqual(entry.status, 'offered')

        # No booking should be created yet (user must accept the offer)
        new_booking = Booking.objects.filter(user=user2, status='pending').first()
        self.assertIsNone(new_booking)

        # User2 accepts the offer
        self.client.login(username='user2', password='password')
        accept_url = reverse('accept_waiting_offer', kwargs={'pk': entry.pk})
        self.client.post(accept_url)

        # Now entry should be fulfilled and booking created
        entry.refresh_from_db()
        self.assertEqual(entry.status, 'fulfilled')

        new_booking = Booking.objects.filter(user=user2, status='pending').first()
        self.assertIsNotNone(new_booking)
        self.assertEqual(new_booking.number_of_guests, 2)

    # --- AC9: No seat freed -> no transfer ---
    def test_no_seat_freed_no_transfer(self):
        """If no seat is freed, waiting entries stay waiting."""
        user2 = User.objects.create_user(username='user2', password='password')
        self._occupy_all_tables(self.future_datetime)

        # User2 joins waiting list
        self.client.login(username='user2', password='password')
        self._post_join()

        # No cancellation happens, so waiting entry should still be 'waiting'
        entry = WaitingList.objects.get(user=user2)
        self.assertEqual(entry.status, 'waiting')

    # --- AC10: Not given to non-eligible user (too-large party) ---
    def test_waiting_list_not_given_to_too_large_party(self):
        """A freed seat should not go to a party too large for the table."""
        user2 = User.objects.create_user(username='user2', password='password')
        self._occupy_all_tables(self.future_datetime)

        # User2 wants 10 guests but biggest table has capacity 8
        self.client.login(username='user2', password='password')
        self._post_join(number_of_guests=10)

        # Verify waiting entry was created (no table has capacity >= 10)
        entry = WaitingList.objects.get(user=user2)
        self.assertEqual(entry.status, 'waiting')

        # Cancel table A1 booking (capacity 4) - still not enough for 10 guests
        self.client.login(username='testuser', password='password')
        booking_a1 = Booking.objects.get(user=self.user, table=self.table)
        cancel_url = reverse('cancel_booking', kwargs={'pk': booking_a1.pk})
        self.client.post(cancel_url)

        # User2's entry (10 guests) should NOT be fulfilled
        entry.refresh_from_db()
        self.assertEqual(entry.status, 'waiting')

    # --- AC12: User can leave/withdraw from waiting list ---
    def test_leave_waiting_list(self):
        self.client.login(username='testuser', password='password')
        self._occupy_all_tables(self.future_datetime)

        self._post_join()

        entry = WaitingList.objects.get(user=self.user)
        leave_url = reverse('leave_waiting_list', kwargs={'pk': entry.pk})
        self.client.post(leave_url)

        entry.refresh_from_db()
        self.assertEqual(entry.status, 'cancelled')

    # --- AC13: Non-owner cannot leave another user's entry ---
    def test_leave_waiting_list_non_owner_404(self):
        self.client.login(username='testuser', password='password')
        self._occupy_all_tables(self.future_datetime)

        # Another user joins waiting list
        user2 = User.objects.create_user(username='user2', password='password')
        user2_client = Client()
        user2_client.login(username='user2', password='password')
        url = reverse('join_waiting_list')
        user2_client.post(url, {
            'booking_date': self.future_datetime.strftime('%Y-%m-%d'),
            'booking_time': self.future_datetime.strftime('%H:%M'),
            'number_of_guests': 2,
            'special_requests': '',
        })

        entry = WaitingList.objects.get(user=user2)
        # testuser tries to leave user2's entry
        leave_url = reverse('leave_waiting_list', kwargs={'pk': entry.pk})
        response = self.client.post(leave_url)
        self.assertEqual(response.status_code, 404)

    # --- Waiting list view ---
    def test_waiting_list_view(self):
        self.client.login(username='testuser', password='password')
        url = reverse('waiting_list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)