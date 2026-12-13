from datetime import date
from io import StringIO

from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.core.management.base import CommandError
from django.test import TestCase, override_settings
from django.utils import timezone
from django.utils.dateparse import parse_datetime

from listings.constants import CATEGORY_CHOICES
from listings.models import Product
from listings.tests.factories import ProductFactory
from rentals.models import Rental
from reviews.models import Review
from users.tests.factories import VerifiedUserFactory

User = get_user_model()
SEED_PREFIX = '017000000'


class SeedDemoCommandTest(TestCase):

    def _run(self, *args, **kwargs):
        out = StringIO()
        call_command('seed_demo', *args, stdout=out, stderr=StringIO(), **kwargs)
        return out.getvalue()

    @override_settings(DEBUG=False)
    def test_refuses_when_debug_false(self):
        with self.assertRaises(CommandError) as ctx:
            self._run()
        self.assertIn('REFUSED', str(ctx.exception))

    @override_settings(DEBUG=False)
    def test_force_flag_bypasses_guard(self):
        out = self._run(force_prod=True)
        self.assertIn('seeded successfully', out)

    @override_settings(DEBUG=True)
    def test_runs_without_error_on_clean_db(self):
        out = self._run()
        self.assertIn('seeded successfully', out)

    @override_settings(DEBUG=True)
    def test_idempotent_double_run(self):
        self._run()
        before_users = User.objects.filter(phone_number__startswith=SEED_PREFIX).count()
        before_products = Product.objects.filter(
            owner__phone_number__startswith=SEED_PREFIX
        ).count()
        self._run()
        self.assertEqual(
            User.objects.filter(phone_number__startswith=SEED_PREFIX).count(),
            before_users,
        )
        self.assertEqual(
            Product.objects.filter(
                owner__phone_number__startswith=SEED_PREFIX
            ).count(),
            before_products,
        )

    @override_settings(DEBUG=True)
    def test_creates_expected_users(self):
        self._run()
        users = User.objects.filter(phone_number__startswith=SEED_PREFIX)
        self.assertGreaterEqual(users.count(), 40)
        for u in users.exclude(phone_number='01700000098'):
            self.assertTrue(u.profile_completed)
            self.assertIn(u.trust_level, ('verified', 'partner'))

    @override_settings(DEBUG=True)
    def test_creates_products_across_categories(self):
        self._run()
        products = Product.objects.filter(owner__phone_number__startswith=SEED_PREFIX)
        self.assertGreaterEqual(products.count(), 150)
        for category, _ in CATEGORY_CHOICES:
            visible = products.filter(category=category, status='active')
            self.assertGreaterEqual(visible.count(), 12, category)
            self.assertFalse(visible.filter(images__isnull=True).exists(), category)

    @override_settings(DEBUG=True)
    def test_listing_copy_uses_valid_choices(self):
        self._run()
        for product in Product.objects.all():
            product.full_clean()

    @override_settings(DEBUG=True)
    def test_every_demo_login_has_listings_rentals_and_requests(self):
        self._run()
        for user in User.objects.filter(phone_number__startswith=SEED_PREFIX, is_staff=False):
            self.assertTrue(user.products.exists(), user)
            self.assertTrue(user.rentals_as_renter.exists(), user)
            self.assertTrue(user.rentals_as_owner.filter(status='pending').exists(), user)

    @override_settings(DEBUG=True)
    def test_bookings_never_overlap_and_dates_make_sense(self):
        self._run()
        now = timezone.now()
        for product in Product.objects.prefetch_related('rentals'):
            booked = sorted(
                (r.start_date, r.end_date) for r in product.rentals.all()
                if r.status in ('accepted', 'in_progress', 'completed')
            )
            for (_, end), (next_start, _) in zip(booked, booked[1:]):
                self.assertLess(end, next_start, product)
            for rental in product.rentals.all():
                self.assertGreaterEqual(rental.created_at, product.created_at)
                stamps = [parse_datetime(e['timestamp']) for e in rental.status_history]
                self.assertEqual(stamps, sorted(stamps))
                self.assertLessEqual(stamps[-1], now)

    @override_settings(DEBUG=True)
    def test_real_accounts_and_their_rentals_survive(self):
        self._run()
        real = VerifiedUserFactory()
        own = ProductFactory(owner=real, title='Real listing')
        demo_user = User.objects.get(phone_number='01700000001')
        demo_item = demo_user.products.filter(status='active').first()
        common = dict(
            start_date=date(2030, 1, 1), end_date=date(2030, 1, 3), duration=2,
            duration_unit='day', unit_price=100, base_cost=200, service_fee=40,
            owner_payout=160, security_deposit=0, purpose='personal',
        )
        rentals = [
            Rental.objects.create(product=own, owner=real, renter=demo_user, **common),
            Rental.objects.create(product=demo_item, owner=demo_user, renter=real, **common),
        ]
        self._run()
        self.assertTrue(Product.objects.filter(pk=own.pk).exists())
        for rental in rentals:
            self.assertTrue(Rental.objects.filter(pk=rental.pk).exists())

    @override_settings(DEBUG=True)
    def test_draft_and_suspended_products_created(self):
        self._run()
        seed_owners = User.objects.filter(phone_number__startswith=SEED_PREFIX)
        self.assertTrue(Product.objects.filter(owner__in=seed_owners, status='draft').exists())
        self.assertTrue(Product.objects.filter(owner__in=seed_owners, status='suspended').exists())

    @override_settings(DEBUG=True)
    def test_all_six_rental_statuses_present(self):
        self._run()
        seed_owners = User.objects.filter(phone_number__startswith=SEED_PREFIX)
        statuses = set(
            Rental.objects.filter(owner__in=seed_owners).values_list('status', flat=True)
        )
        for expected in ('pending', 'accepted', 'in_progress', 'completed', 'rejected', 'cancelled'):
            self.assertIn(expected, statuses)

    @override_settings(DEBUG=True)
    def test_completed_rentals_have_payment_records(self):
        self._run()
        seed_owners = User.objects.filter(phone_number__startswith=SEED_PREFIX)
        for r in Rental.objects.filter(owner__in=seed_owners, status='completed'):
            self.assertTrue(r.payment_records.filter(record_type='rent_collected').exists())
            self.assertTrue(r.payment_records.filter(record_type='owner_payout').exists())

    @override_settings(DEBUG=True)
    def test_reviews_created_on_completed_rentals(self):
        self._run()
        self.assertGreater(Review.objects.count(), 0)

    @override_settings(DEBUG=True)
    def test_status_history_populated_via_transition(self):
        self._run()
        seed_owners = User.objects.filter(phone_number__startswith=SEED_PREFIX)
        completed = Rental.objects.filter(owner__in=seed_owners, status='completed').first()
        self.assertIsNotNone(completed)
        self.assertGreaterEqual(len(completed.status_history), 4)
        history_statuses = [e['status'] for e in completed.status_history]
        self.assertIn('pending', history_statuses)
        self.assertIn('completed', history_statuses)

    @override_settings(DEBUG=True)
    def test_wipe_removes_all_seeded_data(self):
        self._run()
        self.assertGreater(
            User.objects.filter(phone_number__startswith=SEED_PREFIX).count(), 0
        )
        self._run('--wipe')
        self.assertEqual(
            User.objects.filter(phone_number__startswith=SEED_PREFIX).count(), 0
        )
        self.assertEqual(
            Product.objects.filter(owner__phone_number__startswith=SEED_PREFIX).count(), 0
        )

    @override_settings(DEBUG=True)
    def test_wipe_and_reseed_leave_unseeded_accounts_in_demo_range_alone(self):
        # A real account can sit inside the 017000000XX range without having
        # been made by the seeder; only the exact seeded phones count as demo.
        outsider = VerifiedUserFactory(phone_number='01700000000')
        own = ProductFactory(owner=outsider, title='Outsider listing')
        self._run()
        self._run()
        self._run('--wipe')
        self.assertTrue(User.objects.filter(pk=outsider.pk).exists())
        self.assertTrue(Product.objects.filter(pk=own.pk).exists())
