"""
M5 – Edge Case Tests for Waiting List Feature

Covers:
1. Course/table full (no table available)
2. User withdraws from waiting list
3. Duplicate waiting-list request
4. Empty waiting list
5. Invalid student (unauthenticated / non-existent user)
6. Invalid action (accept non-offered entry)
7. Multiple students waiting (FIFO order + first eligible wins)
8. Enrollment capacity reached (party too large for any table)
9. Two students attempting to claim the same offered seat (only first succeeds)
"""
from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from bookings.models import Booking, Table, WaitingList
from django.utils import timezone
from datetime import timedelta


class WaitingListEdgeCases(TestCase):
    def setUp(self):
        self.client = Client()
        self.user1 = User.objects.create_user(username='user1', password='password')
        self.user2 = User.objects.create_user(username='user2', password='password')
        self.user3 = User.objects.create_user(username='user3', password='password')

        # Small table (capacity 2) and large table (capacity 6)
        self.table_small = Table.objects.create(table_number='T1', capacity=2)
        self.table_large = Table.objects.create(table_number='T2', capacity=6)

        # A future datetime aligned to 30-min choices within restaurant hours
        now = timezone.now()
        base = now + timedelta(days=2)
        self.slot = base.replace(hour=19, minute=0, second=0, microsecond=0)

    def _occupy_all_tables(self, dt):
        """Book every table at dt so no table is available."""
        Booking.objects.create(
            user=self.user1, table=self.table_small,
            booking_datetime=dt, number_of_guests=2, status='pending'
        )
        Booking.objects.create(
            user=self.user1, table=self.table_large,
            booking_datetime=dt, number_of_guests=6, status='pending'
        )

    def _login(self, user):
        self.client.login(username=user.username, password='password')

    def _post_join(self, user=None, dt=None, guests=2):
        """POST to join waiting list as given user."""
        if user:
            self._login(user)
        if dt is None:
            dt = self.slot
        return self.client.post(reverse('join_waiting_list'), {
            'booking_date': dt.strftime('%Y-%m-%d'),
            'booking_time': dt.strftime('%H:%M'),
            'number_of_guests': guests,
            'special_requests': '',
        })

    # ------------------------------------------------------------------
    # Edge case 1: Course/table full -> user can join waiting list
    # ------------------------------------------------------------------
    def test_table_full_allows_waiting_list(self):
        self._login(self.user1)
        self._occupy_all_tables(self.slot)
        response = self._post_join(user=self.user1)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(WaitingList.objects.count(), 1)

    # ------------------------------------------------------------------
    # Edge case 2: User withdraws from waiting list
    # ------------------------------------------------------------------
    def test_user_withdraws_from_waiting_list(self):
        self._login(self.user1)
        self._occupy_all_tables(self.slot)
        self._post_join(user=self.user1)
        entry = WaitingList.objects.get(user=self.user1)
        self._login(self.user1)
        response = self.client.post(reverse('leave_waiting_list', kwargs={'pk': entry.pk}))
        self.assertEqual(response.status_code, 302)
        entry.refresh_from_db()
        self.assertEqual(entry.status, 'cancelled')

    # ------------------------------------------------------------------
    # Edge case 3: Duplicate waiting-list request (same user + slot + size)
    # ------------------------------------------------------------------
    def test_duplicate_waiting_entry_rejected(self):
        self._login(self.user1)
        self._occupy_all_tables(self.slot)
        self._post_join(user=self.user1)  # first
        self._post_join(user=self.user1)  # duplicate
        waiting = WaitingList.objects.filter(
            user=self.user1,
            booking_datetime=self.slot,
            number_of_guests=2,
            status='waiting',
        )
        self.assertEqual(waiting.count(), 1)

    # ------------------------------------------------------------------
    # Edge case 4: Empty waiting list view
    # ------------------------------------------------------------------
    def test_empty_waiting_list_view(self):
        self._login(self.user1)
        response = self.client.get(reverse('waiting_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'no waiting list entries')

    # ------------------------------------------------------------------
    # Edge case 5: Invalid student (unauthenticated)
    # ------------------------------------------------------------------
    def test_unauthenticated_cannot_join_waiting_list(self):
        response = self.client.get(reverse('join_waiting_list'))
        self.assertEqual(response.status_code, 302)  # redirect to login

    def test_unauthenticated_cannot_accept_offer(self):
        # Create an offered entry for user1 (simulate via direct DB insert)
        self._occupy_all_tables(self.slot)
        entry = WaitingList.objects.create(
            user=self.user1, booking_datetime=self.slot,
            number_of_guests=2, status='offered'
        )
        response = self.client.post(
            reverse('accept_waiting_offer', kwargs={'pk': entry.pk})
        )
        self.assertEqual(response.status_code, 302)  # redirect to login
        entry.refresh_from_db()
        self.assertEqual(entry.status, 'offered')  # unchanged

    # ------------------------------------------------------------------
    # Edge case 6: Invalid action (accept entry that is not 'offered')
    # ------------------------------------------------------------------
    def test_accept_non_offered_entry_rejected(self):
        self._login(self.user1)
        self._occupy_all_tables(self.slot)
        self._post_join(user=self.user1)  # status = 'waiting'
        entry = WaitingList.objects.get(user=self.user1)
        response = self.client.post(
            reverse('accept_waiting_offer', kwargs={'pk': entry.pk})
        )
        self.assertEqual(response.status_code, 302)
        entry.refresh_from_db()
        self.assertEqual(entry.status, 'waiting')  # still waiting, not changed

    # ------------------------------------------------------------------
    # Edge case 7: Multiple students waiting (FIFO order)
    # ------------------------------------------------------------------
    def test_multiple_students_fifo_order(self):
        self._occupy_all_tables(self.slot)

        self._login(self.user1)
        self._post_join(user=self.user1)

        self._login(self.user2)
        self._post_join(user=self.user2)

        self._login(self.user3)
        self._post_join(user=self.user3)

        entries = list(WaitingList.objects.filter(
            booking_datetime=self.slot, status='waiting'
        ).order_by('created_at'))
        self.assertEqual(len(entries), 3)
        self.assertEqual(entries[0].user, self.user1)
        self.assertEqual(entries[1].user, self.user2)
        self.assertEqual(entries[2].user, self.user3)

    # ------------------------------------------------------------------
    # Edge case 8: Enrollment capacity reached (party too large for any table)
    # ------------------------------------------------------------------
    def test_party_too_large_for_any_table(self):
        """10 guests but largest table capacity is 6 -> waiting list created but never offerable."""
        self._occupy_all_tables(self.slot)
        self._login(self.user1)
        response = self.client.post(reverse('join_waiting_list'), {
            'booking_date': self.slot.strftime('%Y-%m-%d'),
            'booking_time': self.slot.strftime('%H:%M'),
            'number_of_guests': 10,
            'special_requests': '',
        })
        self.assertEqual(response.status_code, 302)
        entry = WaitingList.objects.get(user=self.user1)
        self.assertEqual(entry.status, 'waiting')

        # Free the small table (capacity 2) - still not enough for 10 guests
        Booking.objects.filter(user=self.user1, table=self.table_small).update(status='cancelled')
        from bookings.views import process_seat_freed
        result = process_seat_freed(self.slot, self.table_small)
        self.assertFalse(result)  # no eligible user
        entry.refresh_from_db()
        self.assertEqual(entry.status, 'waiting')  # still waiting

    # ------------------------------------------------------------------
    # Edge case 9: Two students attempting to claim the same offered seat
    # ------------------------------------------------------------------
    def test_two_students_claim_same_offered_seat(self):
        """Only the first student to accept an offered seat gets it."""
        self._occupy_all_tables(self.slot)

        # Both user1 and user2 join waiting list for same slot/size
        self._login(self.user1)
        self._post_join(user=self.user1)

        self._login(self.user2)
        self._post_join(user=self.user2)

        # Cancel user1's booking on small table to free a seat.
        # NOTE: cancel_booking view automatically calls process_seat_freed,
        # which offers the seat to the first FIFO waiting user (user1).
        booking_small = Booking.objects.get(user=self.user1, table=self.table_small)
        self._login(self.user1)
        self.client.post(reverse('cancel_booking', kwargs={'pk': booking_small.pk}))

        # After cancellation, user1 (first in FIFO) should be 'offered',
        # user2 should still be 'waiting'.
        entry1 = WaitingList.objects.get(user=self.user1)
        entry2 = WaitingList.objects.get(user=self.user2)
        self.assertEqual(entry1.status, 'offered')
        self.assertEqual(entry2.status, 'waiting')

        # user1 accepts the offer
        self._login(self.user1)
        self.client.post(reverse('accept_waiting_offer', kwargs={'pk': entry1.pk}))
        entry1.refresh_from_db()
        self.assertEqual(entry1.status, 'fulfilled')
        self.assertTrue(Booking.objects.filter(user=self.user1, status='pending').exists())

        # user2 tries to accept user1's offered entry (non-owner -> 404)
        self._login(self.user2)
        response = self.client.post(
            reverse('accept_waiting_offer', kwargs={'pk': entry1.pk})
        )
        self.assertEqual(response.status_code, 404)

        # user2 cannot accept their own entry because it's still 'waiting', not 'offered'
        response = self.client.post(
            reverse('accept_waiting_offer', kwargs={'pk': entry2.pk})
        )
        self.assertEqual(response.status_code, 302)
        entry2.refresh_from_db()
        self.assertEqual(entry2.status, 'waiting')  # unchanged