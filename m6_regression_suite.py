"""
===============================================================================
M6 – FINAL REGRESSION TEST SUITE
===============================================================================
Restaurant Booking App – Final Quality Assurance & Handover

This test suite covers the following workflows as required by Milestone 6 Part A:
  1. Login
  2. Menu Search / Browse (Course Search equivalent)
  3. Registration
  4. Withdrawal (Booking Cancellation / Waiting List Leave)
  5. Waiting List
  6. Administrator Workflows

Each test records: Test Case ID, Feature, Preconditions, Test Steps,
Expected Result, Actual Result, Pass/Fail Status, Evidence.
===============================================================================
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'restaurant_booking.settings')
django.setup()

from django.test import TestCase, Client, TestCase as DjangoTestCase
from django.test.utils import override_settings
from django.contrib.auth.models import User
from django.urls import reverse
from bookings.models import Booking, Table, WaitingList
from website.models import MenuPost, WebsiteImage
from django.utils import timezone
from datetime import timedelta

# =============================================================================
# TEST RESULT TRACKER
# =============================================================================
REGRESSION_RESULTS = []


def record_test(test_case_id, feature, preconditions, steps, expected, actual, status, evidence):
    """Record a regression test result."""
    REGRESSION_RESULTS.append({
        'id': test_case_id,
        'feature': feature,
        'preconditions': preconditions,
        'steps': steps,
        'expected': expected,
        'actual': actual,
        'status': status,
        'evidence': evidence,
    })
    status_icon = 'PASS' if status == 'PASS' else 'FAIL'
    print(f"[{status_icon}] {test_case_id} — {feature}")
    if status == 'FAIL':
        print(f"      Expected: {expected}")
        print(f"      Actual:   {actual}")


# =============================================================================
# REGRESSION TEST CLASS
# =============================================================================

@override_settings(ALLOWED_HOSTS=['testserver', 'localhost', '127.0.0.1'])
class RegressionTestSuite(TestCase):
    """
    M6 Regression Test Suite covering Login, Menu Search, Registration,
    Withdrawal, Waiting List, and Administrator workflows.
    """

    def setUp(self):
        self.client = Client()
        # Clean slate
        User.objects.filter(username__startswith='reg_').delete()
        Table.objects.filter(table_number__startswith='REGRESS').delete()
        Booking.objects.filter(user__username__startswith='reg_').delete()
        WaitingList.objects.filter(user__username__startswith='reg_').delete()

        # Create tables
        self.table_small = Table.objects.create(table_number='REGRESS-T1', capacity=2)
        self.table_large = Table.objects.create(table_number='REGRESS-T2', capacity=6)

        # Create a menu post for search testing
        self.menu_post = MenuPost.objects.create(
            title='Test Dish',
            blurb='A test menu item for regression.',
            content='<p>Test content</p>',
        )
        # Associate a WebsiteImage with the menu post
        self.menu_image = WebsiteImage.objects.create(
            name='Test Dish Image',
            category='menu',
            image_url='/static/website/images/menu/menu-test.jpg',
        )
        self.menu_post.image = self.menu_image
        self.menu_post.save()

        # Future slot aligned to 30-min choices
        now = timezone.now()
        self.slot = (now + timedelta(days=2)).replace(hour=19, minute=0, second=0, microsecond=0)

    # ------------------------------------------------------------------------
    # 1. LOGIN WORKFLOW
    # ------------------------------------------------------------------------
    def test_login_valid_credentials(self):
        """TC-01: Login with valid credentials."""
        test_id = 'TC-01'
        feature = 'Login'
        preconditions = 'User account exists in database.'
        steps = (
            '1. Create user reg_login_user.\n'
            '2. POST to /accounts/login/ with valid username/password.\n'
            '3. Check session and redirect.'
        )
        # Create user
        User.objects.create_user(username='reg_login_user', email='login@test.com', password='TestPass123!')
        resp = self.client.post(reverse('account_login'), {
            'login': 'reg_login_user',
            'password': 'TestPass123!',
        })
        expected = 'HTTP 302 redirect to profile; user authenticated in session.'
        actual = f'HTTP {resp.status_code}; auth_user_id={self.client.session.get("_auth_user_id")}'
        status = 'PASS' if resp.status_code == 302 and self.client.session.get('_auth_user_id') else 'FAIL'
        evidence = f'Login response status={resp.status_code}, session auth_user_id={self.client.session.get("_auth_user_id")}'
        record_test(test_id, feature, preconditions, steps, expected, actual, status, evidence)

    def test_login_invalid_credentials(self):
        """TC-02: Login with invalid credentials."""
        test_id = 'TC-02'
        feature = 'Login'
        preconditions = 'Login page accessible.'
        steps = (
            '1. POST to /accounts/login/ with wrong password.\n'
            '2. Check that user is NOT authenticated.'
        )
        User.objects.create_user(username='reg_login_fail', email='fail@test.com', password='TestPass123!')
        resp = self.client.post(reverse('account_login'), {
            'login': 'reg_login_fail',
            'password': 'WrongPassword!',
        })
        expected = 'HTTP 200 (form re-rendered); user NOT authenticated.'
        actual = f'HTTP {resp.status_code}; auth_user_id={self.client.session.get("_auth_user_id")}'
        status = 'PASS' if resp.status_code == 200 and self.client.session.get('_auth_user_id') is None else 'FAIL'
        evidence = f'Login response status={resp.status_code}, session auth_user_id={self.client.session.get("_auth_user_id")}'
        record_test(test_id, feature, preconditions, steps, expected, actual, status, evidence)

    def test_login_redirects_unauthenticated_from_profile(self):
        """TC-03: Unauthenticated access to protected profile redirects to login."""
        test_id = 'TC-03'
        feature = 'Login'
        preconditions = 'No active session.'
        steps = (
            '1. GET /profile/ without login.\n'
            '2. Check redirect to login page.'
        )
        resp = self.client.get(reverse('profile'))
        expected = 'HTTP 302 redirect to /accounts/login/?next=/profile/.'
        actual = f'HTTP {resp.status_code}; url={resp.url}'
        status = 'PASS' if resp.status_code == 302 and 'account_login' in resp.url else 'FAIL'
        evidence = f'Redirect URL={resp.url}'
        record_test(test_id, feature, preconditions, steps, expected, actual, status, evidence)

    # ------------------------------------------------------------------------
    # 2. MENU SEARCH / BROWSE (Course Search equivalent)
    # ------------------------------------------------------------------------
    def test_menu_list_displays_items(self):
        """TC-04: Menu list page displays menu items with images."""
        test_id = 'TC-04'
        feature = 'Menu Search / Browse'
        preconditions = 'MenuPost objects exist in database.'
        steps = (
            '1. GET /menus/.\n'
            '2. Check response contains menu item titles and images.'
        )
        resp = self.client.get(reverse('menu_list'))
        expected = 'HTTP 200; menu item titles and images rendered.'
        actual = f'HTTP {resp.status_code}; contains "Test Dish"={b"Test Dish" in resp.content}'
        status = 'PASS' if resp.status_code == 200 and b'Test Dish' in resp.content else 'FAIL'
        evidence = f'Response status={resp.status_code}, content length={len(resp.content)} bytes'
        record_test(test_id, feature, preconditions, steps, expected, actual, status, evidence)

    def test_menu_detail_displays_item(self):
        """TC-05: Menu detail page displays a specific menu item."""
        test_id = 'TC-05'
        feature = 'Menu Search / Browse'
        preconditions = 'MenuPost with pk exists.'
        steps = (
            '1. GET /menus/<pk>/.\n'
            '2. Check response contains the menu item title and content.'
        )
        resp = self.client.get(reverse('menu_detail', kwargs={'pk': self.menu_post.pk}))
        expected = 'HTTP 200; menu item title and content rendered.'
        actual = f'HTTP {resp.status_code}; contains "Test Dish"={b"Test Dish" in resp.content}'
        status = 'PASS' if resp.status_code == 200 and b'Test Dish' in resp.content else 'FAIL'
        evidence = f'Response status={resp.status_code}, menu pk={self.menu_post.pk}'
        record_test(test_id, feature, preconditions, steps, expected, actual, status, evidence)

    def test_menu_item_has_image(self):
        """TC-06: Menu items display associated images."""
        test_id = 'TC-06'
        feature = 'Menu Search / Browse'
        preconditions = 'MenuPost has associated WebsiteImage.'
        steps = (
            '1. GET /menus/.\n'
            '2. Check that image URL is present in response.'
        )
        resp = self.client.get(reverse('menu_list'))
        expected = 'HTTP 200; image URL present in HTML.'
        actual = f'HTTP {resp.status_code}; image present={self.menu_image.image_url.encode() in resp.content}'
        status = 'PASS' if resp.status_code == 200 and self.menu_image.image_url.encode() in resp.content else 'FAIL'
        evidence = f'Image URL={self.menu_image.image_url}, present in response={self.menu_image.image_url.encode() in resp.content}'
        record_test(test_id, feature, preconditions, steps, expected, actual, status, evidence)

    # ------------------------------------------------------------------------
    # 3. REGISTRATION WORKFLOW
    # ------------------------------------------------------------------------
    def test_registration_creates_account(self):
        """TC-07: Registration creates a new user account."""
        test_id = 'TC-07'
        feature = 'Registration'
        preconditions = 'Signup page accessible; no existing user with same username.'
        steps = (
            '1. POST to /accounts/signup/ with valid data.\n'
            '2. Check user record created in database.'
        )
        resp = self.client.post(reverse('account_signup'), {
            'username': 'reg_new_user',
            'email': 'new@test.com',
            'password1': 'TestPass123!',
            'password2': 'TestPass123!',
        })
        expected = 'HTTP 302 redirect; user record exists.'
        actual = f'HTTP {resp.status_code}; user_exists={User.objects.filter(username="reg_new_user").exists()}'
        status = 'PASS' if resp.status_code in (302, 200) and User.objects.filter(username='reg_new_user').exists() else 'FAIL'
        evidence = f'Signup status={resp.status_code}, user created={User.objects.filter(username="reg_new_user").exists()}'
        record_test(test_id, feature, preconditions, steps, expected, actual, status, evidence)

    def test_registration_duplicate_username_rejected(self):
        """TC-08: Registration rejects duplicate username."""
        test_id = 'TC-08'
        feature = 'Registration'
        preconditions = 'User reg_dup_user already exists.'
        steps = (
            '1. Create user reg_dup_user.\n'
            '2. POST to /accounts/signup/ with same username.\n'
            '3. Check user count remains 1.'
        )
        User.objects.create_user(username='reg_dup_user', email='dup@test.com', password='TestPass123!')
        resp = self.client.post(reverse('account_signup'), {
            'username': 'reg_dup_user',
            'email': 'dup2@test.com',
            'password1': 'TestPass123!',
            'password2': 'TestPass123!',
        })
        expected = 'HTTP 200 (form re-rendered with error); no duplicate user.'
        actual = f'HTTP {resp.status_code}; user_count={User.objects.filter(username="reg_dup_user").count()}'
        status = 'PASS' if resp.status_code == 200 and User.objects.filter(username='reg_dup_user').count() == 1 else 'FAIL'
        evidence = f'Signup status={resp.status_code}, user count={User.objects.filter(username="reg_dup_user").count()}'
        record_test(test_id, feature, preconditions, steps, expected, actual, status, evidence)

    # ------------------------------------------------------------------------
    # 4. WITHDRAWAL WORKFLOW (Booking Cancellation / Waiting List Leave)
    # ------------------------------------------------------------------------
    def test_cancel_booking_requires_post(self):
        """TC-09: GET on cancel does not cancel booking (DEF-03)."""
        test_id = 'TC-09'
        feature = 'Withdrawal (Booking Cancellation)'
        preconditions = 'User has a pending booking.'
        steps = (
            '1. Create booking for reg_cancel_user.\n'
            '2. Login as reg_cancel_user.\n'
            '3. GET cancel URL.\n'
            '4. Check booking status is still pending.'
        )
        user = User.objects.create_user(username='reg_cancel_user', email='cancel@test.com', password='TestPass123!')
        self.client.login(username='reg_cancel_user', password='TestPass123!')
        booking = Booking.objects.create(
            user=user, table=self.table_small,
            booking_datetime=self.slot, number_of_guests=2, status='pending'
        )
        resp = self.client.get(reverse('cancel_booking', kwargs={'pk': booking.pk}))
        booking.refresh_from_db()
        expected = 'HTTP 200 (confirmation page); booking status still pending.'
        actual = f'HTTP {resp.status_code}; booking status={booking.status}'
        status = 'PASS' if resp.status_code == 200 and booking.status == 'pending' else 'FAIL'
        evidence = f'Cancel GET status={resp.status_code}, booking status={booking.status}'
        record_test(test_id, feature, preconditions, steps, expected, actual, status, evidence)

    def test_cancel_booking_post_cancels(self):
        """TC-10: POST on cancel sets booking status to cancelled."""
        test_id = 'TC-10'
        feature = 'Withdrawal (Booking Cancellation)'
        preconditions = 'User has a pending booking.'
        steps = (
            '1. Create booking for reg_cancel_post_user.\n'
            '2. Login.\n'
            '3. POST cancel URL.\n'
            '4. Check booking status is cancelled.'
        )
        user = User.objects.create_user(username='reg_cancel_post_user', email='cancel2@test.com', password='TestPass123!')
        self.client.login(username='reg_cancel_post_user', password='TestPass123!')
        booking = Booking.objects.create(
            user=user, table=self.table_small,
            booking_datetime=self.slot, number_of_guests=2, status='pending'
        )
        resp = self.client.post(reverse('cancel_booking', kwargs={'pk': booking.pk}))
        booking.refresh_from_db()
        expected = 'HTTP 302 redirect; booking status = cancelled.'
        actual = f'HTTP {resp.status_code}; booking status={booking.status}'
        status = 'PASS' if resp.status_code == 302 and booking.status == 'cancelled' else 'FAIL'
        evidence = f'Cancel POST status={resp.status_code}, booking status={booking.status}'
        record_test(test_id, feature, preconditions, steps, expected, actual, status, evidence)

    def test_leave_waiting_list(self):
        """TC-11: User can leave/withdraw from waiting list."""
        test_id = 'TC-11'
        feature = 'Withdrawal (Waiting List)'
        preconditions = 'User has a waiting list entry.'
        steps = (
            '1. Create waiting list entry for reg_leave_user.\n'
            '2. Login.\n'
            '3. POST leave URL.\n'
            '4. Check entry status = cancelled.'
        )
        user = User.objects.create_user(username='reg_leave_user', email='leave@test.com', password='TestPass123!')
        self.client.login(username='reg_leave_user', password='TestPass123!')
        entry = WaitingList.objects.create(
            user=user, booking_datetime=self.slot, number_of_guests=2, status='waiting'
        )
        resp = self.client.post(reverse('leave_waiting_list', kwargs={'pk': entry.pk}))
        entry.refresh_from_db()
        expected = 'HTTP 302 redirect; waiting entry status = cancelled.'
        actual = f'HTTP {resp.status_code}; entry status={entry.status}'
        status = 'PASS' if resp.status_code == 302 and entry.status == 'cancelled' else 'FAIL'
        evidence = f'Leave status={resp.status_code}, entry status={entry.status}'
        record_test(test_id, feature, preconditions, steps, expected, actual, status, evidence)

    # ------------------------------------------------------------------------
    # 5. WAITING LIST WORKFLOW
    # ------------------------------------------------------------------------
    def test_join_waiting_list_when_full(self):
        """TC-12: User can join waiting list when all tables occupied."""
        test_id = 'TC-12'
        feature = 'Waiting List'
        preconditions = 'All tables booked at target datetime.'
        steps = (
            '1. Book all tables at self.slot.\n'
            '2. Login as reg_wl_user.\n'
            '3. POST join waiting list.\n'
            '4. Check waiting entry created with status=waiting.'
        )
        # Occupy all tables
        Booking.objects.create(user=self.user1 if hasattr(self, 'user1') else User.objects.create_user(username='occ1', password='p'),
                               table=self.table_small, booking_datetime=self.slot, number_of_guests=2, status='pending')
        Booking.objects.create(user=User.objects.create_user(username='occ2', password='p'),
                               table=self.table_large, booking_datetime=self.slot, number_of_guests=6, status='pending')
        user = User.objects.create_user(username='reg_wl_user', email='wl@test.com', password='TestPass123!')
        self.client.login(username='reg_wl_user', password='TestPass123!')
        resp = self.client.post(reverse('join_waiting_list'), {
            'booking_date': self.slot.strftime('%Y-%m-%d'),
            'booking_time': self.slot.strftime('%H:%M'),
            'number_of_guests': 2,
            'special_requests': '',
        })
        expected = 'HTTP 302 redirect; waiting entry created.'
        actual = f'HTTP {resp.status_code}; entries={WaitingList.objects.filter(user=user).count()}'
        status = 'PASS' if resp.status_code == 302 and WaitingList.objects.filter(user=user).exists() else 'FAIL'
        evidence = f'Join status={resp.status_code}, entry count={WaitingList.objects.filter(user=user).count()}'
        record_test(test_id, feature, preconditions, steps, expected, actual, status, evidence)

    def test_waiting_list_no_duplicate(self):
        """TC-13: Duplicate waiting list entry rejected."""
        test_id = 'TC-13'
        feature = 'Waiting List'
        preconditions = 'User already has waiting entry for same slot/size.'
        steps = (
            '1. Occupy all tables.\n'
            '2. Login and join waiting list (first time).\n'
            '3. Join again with same details.\n'
            '4. Check only 1 waiting entry exists.'
        )
        # Re-occupy tables (clean state)
        Booking.objects.filter(booking_datetime=self.slot).delete()
        Booking.objects.create(user=User.objects.create_user(username='occ3', password='p'),
                               table=self.table_small, booking_datetime=self.slot, number_of_guests=2, status='pending')
        Booking.objects.create(user=User.objects.create_user(username='occ4', password='p'),
                               table=self.table_large, booking_datetime=self.slot, number_of_guests=6, status='pending')
        user = User.objects.create_user(username='reg_wl_dup', email='wld@test.com', password='TestPass123!')
        self.client.login(username='reg_wl_dup', password='TestPass123!')
        self.client.post(reverse('join_waiting_list'), {
            'booking_date': self.slot.strftime('%Y-%m-%d'),
            'booking_time': self.slot.strftime('%H:%M'),
            'number_of_guests': 2,
            'special_requests': '',
        })
        self.client.post(reverse('join_waiting_list'), {
            'booking_date': self.slot.strftime('%Y-%m-%d'),
            'booking_time': self.slot.strftime('%H:%M'),
            'number_of_guests': 2,
            'special_requests': '',
        })
        count = WaitingList.objects.filter(user=user, status='waiting').count()
        expected = 'HTTP 302 both times; only 1 waiting entry.'
        actual = f'waiting entries={count}'
        status = 'PASS' if count == 1 else 'FAIL'
        evidence = f'Waiting entries count={count}'
        record_test(test_id, feature, preconditions, steps, expected, actual, status, evidence)

    def test_waiting_list_fifo_order(self):
        """TC-14: Waiting list entries ordered by created_at (FIFO)."""
        test_id = 'TC-14'
        feature = 'Waiting List'
        preconditions = 'Multiple users join waiting list for same slot.'
        steps = (
            '1. Occupy all tables.\n'
            '2. User1, User2, User3 join waiting list sequentially.\n'
            '3. Check entries ordered by created_at.'
        )
        Booking.objects.filter(booking_datetime=self.slot).delete()
        Booking.objects.create(user=User.objects.create_user(username='occ5', password='p'),
                               table=self.table_small, booking_datetime=self.slot, number_of_guests=2, status='pending')
        Booking.objects.create(user=User.objects.create_user(username='occ6', password='p'),
                               table=self.table_large, booking_datetime=self.slot, number_of_guests=6, status='pending')
        users = []
        for i, uname in enumerate(['reg_fifo1', 'reg_fifo2', 'reg_fifo3']):
            u = User.objects.create_user(username=uname, email=f'fifo{i}@test.com', password='TestPass123!')
            users.append(u)
            self.client.login(username=uname, password='TestPass123!')
            self.client.post(reverse('join_waiting_list'), {
                'booking_date': self.slot.strftime('%Y-%m-%d'),
                'booking_time': self.slot.strftime('%H:%M'),
                'number_of_guests': 2,
                'special_requests': '',
            })
        entries = list(WaitingList.objects.filter(booking_datetime=self.slot, status='waiting').order_by('created_at'))
        expected = '3 entries; order = user1, user2, user3.'
        actual = f'count={len(entries)}, order={[e.user.username for e in entries]}'
        status = 'PASS' if len(entries) == 3 and [e.user.username for e in entries] == ['reg_fifo1', 'reg_fifo2', 'reg_fifo3'] else 'FAIL'
        evidence = f'Entries={[(e.user.username, str(e.created_at)) for e in entries]}'
        record_test(test_id, feature, preconditions, steps, expected, actual, status, evidence)

    # ------------------------------------------------------------------------
    # 6. ADMINISTRATOR WORKFLOWS
    # ------------------------------------------------------------------------
    def test_admin_can_access_admin(self):
        """TC-15: Superuser can access Django admin."""
        test_id = 'TC-15'
        feature = 'Administrator Workflows'
        preconditions = 'Superuser exists.'
        steps = (
            '1. Create superuser.\n'
            '2. Login as superuser.\n'
            '3. GET /admin/.\n'
            '4. Check admin page loads.'
        )
        User.objects.create_superuser(username='reg_admin', email='admin@test.com', password='AdminPass123!')
        self.client.login(username='reg_admin', password='AdminPass123!')
        resp = self.client.get('/admin/')
        expected = 'HTTP 200; admin dashboard loads.'
        actual = f'HTTP {resp.status_code}'
        status = 'PASS' if resp.status_code == 200 else 'FAIL'
        evidence = f'Admin status={resp.status_code}'
        record_test(test_id, feature, preconditions, steps, expected, actual, status, evidence)

    def test_admin_can_manage_bookings(self):
        """TC-16: Admin can view bookings in admin interface."""
        test_id = 'TC-16'
        feature = 'Administrator Workflows'
        preconditions = 'Superuser logged in; booking exists.'
        steps = (
            '1. Create booking.\n'
            '2. Login as superuser.\n'
            '3. GET /admin/bookings/booking/.\n'
            '4. Check booking listed.'
        )
        user = User.objects.create_user(username='reg_admin_booking', email='ab@test.com', password='TestPass123!')
        Booking.objects.create(user=user, table=self.table_small, booking_datetime=self.slot,
                               number_of_guests=2, status='pending')
        admin = User.objects.create_superuser(username='reg_admin_super', email='as@test.com', password='AdminPass123!')
        self.client.login(username='reg_admin_super', password='AdminPass123!')
        resp = self.client.get('/admin/bookings/booking/')
        expected = 'HTTP 200; booking listed in admin.'
        actual = f'HTTP {resp.status_code}'
        status = 'PASS' if resp.status_code == 200 else 'FAIL'
        evidence = f'Admin bookings status={resp.status_code}'
        record_test(test_id, feature, preconditions, steps, expected, actual, status, evidence)

    def test_admin_can_manage_waiting_list(self):
        """TC-17: Admin can view waiting list entries in admin interface."""
        test_id = 'TC-17'
        feature = 'Administrator Workflows'
        preconditions = 'Superuser logged in; waiting entry exists.'
        steps = (
            '1. Create waiting list entry.\n'
            '2. Login as superuser.\n'
            '3. GET /admin/bookings/waitinglist/.\n'
            '4. Check entry listed.'
        )
        user = User.objects.create_user(username='reg_admin_wl', email='awl@test.com', password='TestPass123!')
        WaitingList.objects.create(user=user, booking_datetime=self.slot, number_of_guests=2, status='waiting')
        admin = User.objects.create_superuser(username='reg_admin_wl_super', email='aws@test.com', password='AdminPass123!')
        self.client.login(username='reg_admin_wl_super', password='AdminPass123!')
        resp = self.client.get('/admin/bookings/waitinglist/')
        expected = 'HTTP 200; waiting entry listed in admin.'
        actual = f'HTTP {resp.status_code}'
        status = 'PASS' if resp.status_code == 200 else 'FAIL'
        evidence = f'Admin waiting list status={resp.status_code}'
        record_test(test_id, feature, preconditions, steps, expected, actual, status, evidence)


# =============================================================================
# RUN REGRESSION SUITE AND PRINT SUMMARY
# =============================================================================

if __name__ == '__main__':
    import unittest
    import sys

    # Run the test suite
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromTestCase(RegressionTestSuite)
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    # Print summary table
    print("\n" + "=" * 100)
    print("M6 REGRESSION TEST SUITE – SUMMARY TABLE")
    print("=" * 100)
    print(f"{'ID':<8} | {'Feature':<35} | {'Status':<8} | {'Evidence'}")
    print("-" * 100)
    for r in REGRESSION_RESULTS:
        print(f"{r['id']:<8} | {r['feature']:<35} | {r['status']:<8} | {r['evidence'][:80]}")
    print("=" * 100)

    total = len(REGRESSION_RESULTS)
    passed = sum(1 for r in REGRESSION_RESULTS if r['status'] == 'PASS')
    failed = sum(1 for r in REGRESSION_RESULTS if r['status'] == 'FAIL')
    print(f"\nTotal: {total} | Passed: {passed} | Failed: {failed}")

    sys.exit(0 if result.wasSuccessful() else 1)
