from django.test import TestCase
from django.contrib.auth.models import User
from bookings.models import Table
from website.forms import BookingForm

class TestBookingForm(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='password')
        self.table = Table.objects.create(table_number='A1', capacity=4)

    def test_form_missing_required_fields(self):
        # DEF-01 (M3): corrected test. BookingForm has NO `user` field (user is set
        # by the view) and produces no `booking_datetime` ERROR key; on empty data
        # it reports errors on `number_of_guests`, `booking_date`, `booking_time`.
        # (Previously this test asserted non-existent keys and always failed.)
        form = BookingForm(data={})
        self.assertFalse(form.is_valid())
        self.assertIn('number_of_guests', form.errors)
        self.assertIn('booking_date', form.errors)
        self.assertIn('booking_time', form.errors)
        self.assertNotIn('user', form.errors)
        self.assertNotIn('booking_datetime', form.errors)
