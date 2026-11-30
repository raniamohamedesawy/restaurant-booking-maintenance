from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from bookings.models import Booking, Table
from datetime import datetime

class TestViews(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username='testuser', password='password')
        self.table = Table.objects.create(table_number='A1', capacity=4)
        self.booking = Booking.objects.create(
            user=self.user,
            table=self.table,
            booking_datetime=datetime(2030, 1, 1, 19, 0),
            number_of_guests=2,
            status='pending',
            special_requests='Test view'
        )

    def test_profile_redirect_if_not_logged_in(self):
        response = self.client.get(reverse('profile'))
        self.assertRedirects(response, '/accounts/login/?next=/profile/')

    def test_profile_logged_in(self):
        self.client.login(username='testuser', password='password')
        response = self.client.get(reverse('profile'))
        self.assertEqual(response.status_code, 200)

    # --- DEF-03 (M3): cancellation must require POST + CSRF; GET must NOT cancel ---
    def _cancel_url(self):
        return reverse('cancel_booking', kwargs={'pk': self.booking.pk})

    def test_cancel_booking_get_does_not_cancel(self):
        self.client.login(username='testuser', password='password')
        response = self.client.get(self._cancel_url())
        self.booking.refresh_from_db()
        self.assertEqual(self.booking.status, 'pending')   # GET has NO side effect
        self.assertEqual(response.status_code, 200)        # shows confirmation page

    def test_cancel_booking_post_cancels(self):
        self.client.login(username='testuser', password='password')
        response = self.client.post(self._cancel_url())
        self.booking.refresh_from_db()
        self.assertEqual(self.booking.status, 'cancelled')
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, reverse('profile'))

    def test_cancel_booking_requires_csrf(self):
        csrf_client = Client(enforce_csrf_checks=True)
        csrf_client.login(username='testuser', password='password')
        response = csrf_client.post(self._cancel_url())    # no CSRF token
        self.booking.refresh_from_db()
        self.assertEqual(response.status_code, 403)
        self.assertEqual(self.booking.status, 'pending')   # not cancelled

    def test_cancel_booking_non_owner_404(self):
        User.objects.create_user(username='other', password='password')
        self.client.login(username='other', password='password')
        response = self.client.post(self._cancel_url())
        self.booking.refresh_from_db()
        self.assertEqual(response.status_code, 404)
        self.assertEqual(self.booking.status, 'pending')

    def test_cancel_booking_requires_login(self):
        response = self.client.post(self._cancel_url())
        self.booking.refresh_from_db()
        self.assertEqual(response.status_code, 302)        # redirect to login
        self.assertEqual(self.booking.status, 'pending')
