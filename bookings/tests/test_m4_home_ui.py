"""M4 (adaptive + perfective) regression tests for home UI + Bootstrap 5 + CSS reconciliation.

No schema change; perfective home improvements must not break existing behavior.
"""
from pathlib import Path

from django.conf import settings
from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from bookings.models import Booking
from website.models import WebsiteImage

BASE_DIR = Path(settings.BASE_DIR)


class M4HomeUiTest(TestCase):
    # ---- Perfective: home UI works with 0 website images (baseline) ----
    def test_home_renders_without_any_website_image(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        html = response.content.decode()
        # no empty background-image url('')
        self.assertNotIn("url('')", html)
        self.assertNotIn('url("")', html)
        # empty-state shown when no featured dishes
        self.assertIn('Featured dishes coming soon', html)
        # no image modifiers when there is no image
        self.assertNotIn('hero--has-image', html)
        self.assertNotIn('testimonials--has-image', html)
        # no empty card-text / non-existent dish.description rendered
        self.assertNotIn('card-text', html)
        # CTAs still present and working
        self.assertIn('Book Now', html)
        self.assertIn('Explore Our Menus', html)
        self.assertIn(reverse('create_booking'), html)
        self.assertIn(reverse('menu_list'), html)

    def test_home_renders_with_website_images(self):
        WebsiteImage.objects.create(
            name='Hero', category='hero', image_url='https://example.com/hero.jpg')
        WebsiteImage.objects.create(
            name='Dish', category='featured_dish', image_url='https://example.com/dish.jpg')
        WebsiteImage.objects.create(
            name='TB', category='testimonial_background',
            image_url='https://example.com/tb.jpg')
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        html = response.content.decode()
        self.assertIn('hero--has-image', html)
        self.assertIn('testimonials--has-image', html)
        self.assertIn('https://example.com/hero.jpg', html)
        self.assertIn('https://example.com/dish.jpg', html)
        self.assertIn('https://example.com/tb.jpg', html)
        self.assertNotIn('Featured dishes coming soon', html)
        self.assertNotIn("url('')", html)
        # alt text present on featured dish image
        self.assertIn('alt="Dish"', html)

    # ---- Adaptive: Bootstrap 5 markup, no jQuery ----
    def test_base_uses_bootstrap5_and_no_jquery(self):
        base = (BASE_DIR / 'website' / 'templates' / 'base.html').read_text(encoding='utf-8')
        self.assertIn('bootstrap@5.3.3', base)
        self.assertIn('bootstrap.bundle.min.js', base)
        self.assertIn('data-bs-toggle', base)
        self.assertIn('data-bs-target', base)
        self.assertIn('ms-auto', base)
        self.assertNotIn('bootstrap/4.5.2', base)
        self.assertNotIn('data-toggle=', base)
        self.assertNotIn('data-target=', base)
        self.assertNotIn('ml-auto', base)
        self.assertNotIn('jquery', base.lower())
        self.assertNotIn('@popperjs/core', base)

    def test_booking_list_bootstrap5_renames(self):
        tpl = (BASE_DIR / 'bookings' / 'templates' / 'bookings' / 'booking_list.html').read_text(
            encoding='utf-8')
        self.assertIn('table-dark', tpl)
        self.assertIn('text-md-start', tpl)
        self.assertNotIn('thead-dark', tpl)
        self.assertNotIn('text-md-left', tpl)

    # ---- Perfective home: no empty non-existent description; responsive ----
    def test_home_template_no_missing_description_and_responsive(self):
        tpl = (BASE_DIR / 'website' / 'templates' / 'website' / 'home.html').read_text(
            encoding='utf-8')
        self.assertNotIn('dish.description', tpl)   # WebsiteImage has no `description`
        self.assertNotIn('url(\'\')', tpl)
        self.assertIn('col-12 col-sm-6 col-md-4', tpl)  # responsive grid
        self.assertIn('empty-state', tpl)
        self.assertIn('loading="lazy"', tpl)

    # ---- Adaptive CSS reconciliation: undefined --color-* now defined ----
    def test_css_reconciliation_defines_color_vars(self):
        css = (BASE_DIR / 'static' / 'css' / 'style.css').read_text(encoding='utf-8')
        for var in (
            '--color-accent', '--color-primary', '--color-bg-light',
            '--color-bg-dark', '--color-text-light', '--color-text-dark',
            '--color-border',
        ):
            self.assertIn(f'{var}:', css, f'{var} should be defined in :root')


class M4RegressionSmokeTest(TestCase):
    """M4 regression smoke: registration + withdrawal + login must still function."""

    def test_registration_signup_creates_account(self):
        url = reverse('account_signup')
        self.assertEqual(self.client.get(url).status_code, 200)
        n = User.objects.count()
        resp = self.client.post(url, {
            'username': 'm4user',
            'email': 'm4@example.com',
            'password1': 'Sup3rSecret!xyz',
            'password2': 'Sup3rSecret!xyz',
        })
        self.assertIn(resp.status_code, (200, 302))
        self.assertEqual(User.objects.count(), n + 1)
        self.assertTrue(User.objects.filter(username='m4user').exists())

    def test_login_and_protected_profile(self):
        User.objects.create_user(username='m4user', password='Sup3rSecret!xyz', email='m4@example.com')
        self.assertEqual(self.client.get(reverse('profile')).status_code, 302)
        self.client.post(reverse('account_login'), {'login': 'm4user', 'password': 'Sup3rSecret!xyz'})
        self.assertTrue(self.client.session.get('_auth_user_id'))
        self.assertEqual(self.client.get(reverse('profile')).status_code, 200)

    def test_withdrawal_cancel_booking_still_works(self):
        user = User.objects.create_user(username='m4user', password='pw', email='m4@example.com')
        self.client.login(username='m4user', password='pw')
        booking = Booking.objects.create(
            user=user,
            booking_datetime=timezone.now() + timezone.timedelta(days=1),
            number_of_guests=1, status='pending',
        )
        resp = self.client.post(reverse('cancel_booking', kwargs={'pk': booking.pk}))
        booking.refresh_from_db()
        self.assertEqual(booking.status, 'cancelled')
        self.assertEqual(resp.status_code, 302)
