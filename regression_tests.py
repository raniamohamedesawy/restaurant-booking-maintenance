"""
M4 – Regression Test Suite
Tests existing workflows: Login, Registration, Booking creation, Cancellation, Waiting list withdrawal.
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'restaurant_booking.settings')
django.setup()

from django.test import Client
from django.test.utils import override_settings
from django.contrib.auth.models import User
from django.urls import reverse
from bookings.models import Booking, Table, WaitingList
from django.utils import timezone
from datetime import timedelta

print("=" * 70)
print("M4 – REGRESSION TEST SUITE")
print("=" * 70)

@override_settings(ALLOWED_HOSTS=['testserver', 'localhost', '127.0.0.1'])
def run_tests():
    client = Client()
    results = []

    def check(name, condition, detail=""):
        status = "PASS" if condition else "FAIL"
        results.append((name, status, detail))
        print(f"[{status}] {name}" + (f" — {detail}" if detail else ""))

    # Clean up any previous test data
    User.objects.filter(username='regression_user').delete()
    Table.objects.filter(table_number__startswith='REGRESS').delete()

    # ------------------------------------------------------------------
    # 1. Registration (Signup)
    # ------------------------------------------------------------------
    print("\n--- 1. Registration (Signup) ---")
    resp = client.post(reverse('account_signup'), {
        'username': 'regression_user',
        'email': 'regression@example.com',
        'password1': 'TestPass123!',
        'password2': 'TestPass123!',
    })
    check("Signup creates user", resp.status_code in (302, 200),
          f"status={resp.status_code}")
    user_exists = User.objects.filter(username='regression_user').exists()
    check("User record created", user_exists)

    # ------------------------------------------------------------------
    # 2. Login
    # ------------------------------------------------------------------
    print("\n--- 2. Login ---")
    resp = client.post(reverse('account_login'), {
        'login': 'regression_user',
        'password': 'TestPass123!',
    })
    check("Login redirects", resp.status_code == 302,
          f"status={resp.status_code}")
    check("User is authenticated", client.session.get('_auth_user_id') is not None)

    # ------------------------------------------------------------------
    # 3. Create Booking
    # ------------------------------------------------------------------
    print("\n--- 3. Create Booking ---")
    # Create a table with unique number for this test
    table, _ = Table.objects.get_or_create(table_number='REGRESS-T1', defaults={'capacity': 4})

    # Use a far-future datetime within restaurant hours (12:00-22:00, 30-min intervals)
    base = timezone.now() + timedelta(days=30)
    future_dt = base.replace(hour=19, minute=0, second=0, microsecond=0)
    resp = client.post(reverse('create_booking'), {
        'booking_date': future_dt.strftime('%Y-%m-%d'),
        'booking_time': future_dt.strftime('%H:%M'),
        'number_of_guests': 2,
        'special_requests': 'Window seat please',
    })
    check("Booking creation redirects", resp.status_code == 302,
          f"status={resp.status_code}")
    booking_exists = Booking.objects.filter(user__username='regression_user').exists()
    check("Booking record created", booking_exists)

    booking = Booking.objects.filter(user__username='regression_user').first()
    check("Booking has table assigned", booking is not None and booking.table is not None)

    # ------------------------------------------------------------------
    # 4. Booking List (Profile) view
    # ------------------------------------------------------------------
    print("\n--- 4. Booking List (Profile) ---")
    resp = client.get(reverse('profile'))
    check("Profile page loads", resp.status_code == 200,
          f"status={resp.status_code}")

    # ------------------------------------------------------------------
    # 5. Update Booking
    # ------------------------------------------------------------------
    print("\n--- 5. Update Booking ---")
    if booking:
        new_dt = timezone.now() + timedelta(days=31)
        new_dt = new_dt.replace(hour=20, minute=30, second=0, microsecond=0)
        resp = client.post(reverse('update_booking', args=[booking.pk]), {
            'booking_date': new_dt.strftime('%Y-%m-%d'),
            'booking_time': new_dt.strftime('%H:%M'),
            'number_of_guests': 3,
            'special_requests': 'Updated request',
        })
        check("Booking update redirects", resp.status_code == 302,
              f"status={resp.status_code}")
        booking.refresh_from_db()
        check("Booking guests updated", booking.number_of_guests == 3)

    # ------------------------------------------------------------------
    # 6. Cancel Booking (Withdrawal)
    # ------------------------------------------------------------------
    print("\n--- 6. Cancel Booking (Withdrawal) ---")
    if booking:
        resp = client.post(reverse('cancel_booking', args=[booking.pk]))
        check("Cancel redirects", resp.status_code == 302,
              f"status={resp.status_code}")
        booking.refresh_from_db()
        check("Booking status is cancelled", booking.status == 'cancelled')

    # ------------------------------------------------------------------
    # 7. Join Waiting List
    # ------------------------------------------------------------------
    print("\n--- 7. Join Waiting List ---")
    # Create a table and occupy it at 19:00 tomorrow.
    # Delete all other tables so NO table is available -> waiting list accepted
    Table.objects.exclude(table_number='REGRESS-WT').delete()
    wait_table, _ = Table.objects.get_or_create(table_number='REGRESS-WT', defaults={'capacity': 4})
    wait_dt = timezone.now() + timedelta(days=1)
    wait_dt = wait_dt.replace(hour=19, minute=0, second=0, microsecond=0)
    Booking.objects.create(
        user=User.objects.get(username='regression_user'),
        table=wait_table,
        booking_datetime=wait_dt,
        number_of_guests=2,
        status='pending',
    )
    resp = client.post(reverse('join_waiting_list'), {
        'booking_date': wait_dt.strftime('%Y-%m-%d'),
        'booking_time': wait_dt.strftime('%H:%M'),
        'number_of_guests': 2,
        'special_requests': '',
    })
    check("Waiting list join redirects", resp.status_code == 302,
          f"status={resp.status_code}")
    waiting_exists = WaitingList.objects.filter(user__username='regression_user').exists()
    check("Waiting list entry created", waiting_exists)

    # ------------------------------------------------------------------
    # 8. Leave Waiting List (Withdrawal)
    # ------------------------------------------------------------------
    print("\n--- 8. Leave Waiting List (Withdrawal) ---")
    entry = WaitingList.objects.filter(user__username='regression_user').first()
    if entry:
        resp = client.post(reverse('leave_waiting_list', args=[entry.pk]))
        check("Leave waiting list redirects", resp.status_code == 302,
              f"status={resp.status_code}")
        entry.refresh_from_db()
        check("Waiting list entry cancelled", entry.status == 'cancelled')

    # ------------------------------------------------------------------
    # 9. Logout
    # ------------------------------------------------------------------
    print("\n--- 9. Logout ---")
    resp = client.post(reverse('account_logout'))
    check("Logout redirects", resp.status_code == 302,
          f"status={resp.status_code}")
    check("User not authenticated after logout",
          client.session.get('_auth_user_id') is None)

    # ------------------------------------------------------------------
    # Summary
    # ------------------------------------------------------------------
    print("\n" + "=" * 70)
    print("REGRESSION TEST SUMMARY")
    print("=" * 70)
    total = len(results)
    passed = sum(1 for _, s, _ in results if s == 'PASS')
    failed = sum(1 for _, s, _ in results if s == 'FAIL')
    print(f"Total checks: {total}")
    print(f"Passed:       {passed}")
    print(f"Failed:       {failed}")
    print("=" * 70)

    if failed:
        print("\nFAILED CHECKS:")
        for name, status, detail in results:
            if status == 'FAIL':
                print(f"  - {name}: {detail}")
    else:
        print("\nAll regression checks PASSED.")

run_tests()
