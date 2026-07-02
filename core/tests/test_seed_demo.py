from io import StringIO

from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.core.management.base import CommandError
from django.test import TestCase, override_settings

from listings.models import Product
from rentals.models import Rental
from reviews.models import Review

User = get_user_model()
SEED_PREFIX = '+88017000000'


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
        self.assertGreaterEqual(users.count(), 15)
        for u in users.exclude(phone_number='+8801700000098'):
            self.assertTrue(u.profile_completed)
            self.assertIn(u.trust_level, ('verified', 'partner'))

    @override_settings(DEBUG=True)
    def test_creates_products_across_categories(self):
        self._run()
        products = Product.objects.filter(owner__phone_number__startswith=SEED_PREFIX)
        self.assertGreaterEqual(products.count(), 28)
        categories = set(products.values_list('category', flat=True))
        self.assertGreaterEqual(len(categories), 5)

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
