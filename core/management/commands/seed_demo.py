"""
python manage.py seed_demo         — create demo data (DEBUG only by default)
python manage.py seed_demo --wipe  — delete every seeded object and exit
python manage.py seed_demo --i-know-this-is-production  — override DEBUG guard

Run `fetch_demo_photos` first to get real photos; without them every listing
falls back to a generated placeholder picture.

Running it again replaces the demo listings, rentals and reviews with a fresh
set, so dates are always relative to today.

SAFETY RULE: every seeded user's phone is in the normalized 017000000XX range,
and wipe/reseed only touch the exact phones this command creates (SEEDED_PHONES),
so a real account that happens to sit in that range is never touched. Phones are stored normalized
(01XXXXXXXXX) — same form the API produces — so seeded accounts are reachable
via login / password reset.
"""

import io
import random
from datetime import date, datetime, time, timedelta
from decimal import Decimal

from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.files.base import ContentFile
from django.core.files.storage import default_storage
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.db.models import Q
from django.utils import timezone

from core.demo_data.listings import (
    DAY_ONLY_CATEGORIES,
    DRAFT_KEYS,
    LISTINGS,
    PRODUCT_TYPE_ALIASES,
    SUSPENDED_KEYS,
)
from core.demo_data.people import PEOPLE
from core.demo_data.reviews import (
    CATEGORY_REVIEWS,
    GENERAL_REVIEWS,
    OWNER_REVIEWS,
    RENTAL_NOTES,
)
from core.management.commands.fetch_demo_photos import load_manifest
from listings.models import PricingTier, Product, ProductImage, UnavailablePeriod
from rentals.models import PaymentRecord, Rental, compute_end_date
from reviews.models import Review
from users.validators import validate_bd_phone

User = get_user_model()

# Normalized (01XXXXXXXXX) prefix — matches how validate_bd_phone stores every
# seeded phone. Wipe filters on this, so it must be the normalized form.
SEED_PHONE_PREFIX = '017000000'
OPS_PHONE = f'{SEED_PHONE_PREFIX}98'
PARTNER_PHONE = f'{SEED_PHONE_PREFIX}99'
DEMO_PASSWORD = 'demo1234'


def seeded_phones():
    """The exact phones this command creates; nothing else counts as demo."""
    people = [f'{SEED_PHONE_PREFIX}{i:02d}' for i in range(1, len(PEOPLE) + 1)]
    return [OPS_PHONE, PARTNER_PHONE, *people]

# Long-term items where a monthly rental is the normal choice.
MONTHLY_KEYS = {
    'wheelchair', 'hospital-bed', 'oxygen-concentrator', 'baby-crib',
    'treadmill', 'ips-inverter', 'dumbbell', 'harmonium',
}

PLACEHOLDER_COLORS = {
    'photography_videography': (45, 62, 80),
    'sports_outdoor': (39, 174, 96),
    'camping_hiking': (146, 125, 88),
    'travel_luggage': (52, 152, 219),
    'event_party': (155, 89, 182),
    'fashion_accessories': (231, 76, 60),
    'electronics': (41, 128, 185),
    'tools_equipment': (127, 140, 141),
    'musical_instruments': (211, 84, 0),
    'other': (100, 100, 100),
}


def placeholder_image(key, category):
    """Storage path of a plain category-coloured picture, created on first use."""
    from PIL import Image

    path = f'demo/placeholder-{key}.jpg'
    if not default_storage.exists(path):
        buf = io.BytesIO()
        Image.new('RGB', (1200, 900), PLACEHOLDER_COLORS[category]).save(buf, 'JPEG')
        default_storage.save(path, ContentFile(buf.getvalue()))
    return path


def round_price(amount):
    """Round to the kind of number people actually type: 550, 1800, 12500."""
    step = 10 if amount < 500 else 50 if amount < 5000 else 500
    return max(step, int(round(amount / step) * step))


class Command(BaseCommand):
    help = 'Seed demo data for Bhara (DEBUG environments only by default).'

    def add_arguments(self, parser):
        parser.add_argument('--wipe', action='store_true',
                            help='Delete all seeded objects and exit.')
        parser.add_argument('--i-know-this-is-production', action='store_true',
                            dest='force_prod',
                            help='Override the DEBUG guard. You take responsibility.')

    def handle(self, *args, **options):
        if not settings.DEBUG and not options['force_prod']:
            raise CommandError(
                '\n'
                '╔══════════════════════════════════════════════════════╗\n'
                '║  REFUSED: DEBUG is False.                            ║\n'
                '║  This command seeds test data into the database.     ║\n'
                '║  If you REALLY mean to run on production, pass:      ║\n'
                '║    --i-know-this-is-production                       ║\n'
                '╚══════════════════════════════════════════════════════╝'
            )

        if not settings.DEBUG and options['force_prod']:
            self.stderr.write(self.style.WARNING(
                '\n⚠️  WARNING: Running seed_demo on a PRODUCTION database!\n'
                f'   All seeded users have phones starting with {SEED_PHONE_PREFIX}.\n'
                '   Use --wipe to remove them later.\n'
            ))

        if options['wipe']:
            self._wipe()
            return

        self._seed()

    # ------------------------------------------------------------------
    # Removing old demo data
    # ------------------------------------------------------------------

    @transaction.atomic
    def _wipe(self):
        demo_users = User.objects.filter(phone_number__in=seeded_phones())
        count = demo_users.count()
        # Both sides: Rental protects its users, so a demo account that rented a
        # real listing could not be deleted otherwise.
        rentals = Rental.objects.filter(Q(owner__in=demo_users) | Q(renter__in=demo_users))
        PaymentRecord.objects.filter(rental__in=rentals).delete()
        rentals.delete()
        Product.objects.filter(owner__in=demo_users).delete()
        demo_users.delete()
        self.stdout.write(self.style.SUCCESS(
            f'Wiped all seeded data ({count} users + their products/rentals/reviews).'
        ))

    def _clear_previous_run(self):
        """
        Drop demo-to-demo rentals and demo listings. Anything a real account is
        part of stays: their rental, and the demo listing it points to.
        """
        demo_users = User.objects.filter(phone_number__in=seeded_phones())
        rentals = Rental.objects.filter(owner__in=demo_users, renter__in=demo_users)
        PaymentRecord.objects.filter(rental__in=rentals).delete()
        rentals.delete()
        Product.objects.filter(owner__in=demo_users, rentals__isnull=True).delete()

    # ------------------------------------------------------------------
    # Seeding
    # ------------------------------------------------------------------

    @transaction.atomic
    def _seed(self):
        self.rng = random.Random(2026)   # same shape of data on every run
        self.today = date.today()
        self.photos = load_manifest()
        self.booked = {}                 # product id -> [(start, end)]

        self._clear_previous_run()
        self.ops = self._make_user(OPS_PHONE, 'Bhara Ops', 'Dhaka', 'Tejgaon', 1990,
                                   trust_level='partner', is_staff=True)
        self.people = [
            self._make_user(f'{SEED_PHONE_PREFIX}{i:02d}', *person)
            for i, person in enumerate(PEOPLE, start=1)
        ]
        self.people.append(self._make_user(
            PARTNER_PHONE, 'Bhara Official', 'Dhaka', 'Gulshan', 1990, trust_level='partner',
        ))

        self.products = self._make_products()
        self.active = [p for p in self.products if p.status == 'active']
        self._make_rentals()
        self._make_unavailable_periods()
        self._print_summary()

    def _moment(self, day, earliest_hour=8, latest_hour=22):
        """A believable time of day on the given date, never in the future."""
        moment = timezone.make_aware(datetime.combine(day, time(
            self.rng.randint(earliest_hour, latest_hour), self.rng.randint(0, 59),
        )))
        return min(moment, timezone.now() - timedelta(minutes=self.rng.randint(5, 300)))

    def _make_user(self, phone, full_name, district, thana, birth_year,
                   trust_level='verified', is_staff=False):
        user, _ = User.objects.get_or_create(
            phone_number=validate_bd_phone(phone), defaults={'full_name': full_name},
        )
        user.full_name = full_name
        user.trust_level = trust_level
        user.is_staff = is_staff
        user.profile_completed = True
        user.is_approved = True
        user.date_of_birth = date(birth_year, self.rng.randint(1, 12), self.rng.randint(1, 28))
        user.district = district
        user.thana = thana
        user.full_address = (
            f'House {self.rng.randint(1, 120)}, Road {self.rng.randint(1, 27)}, {thana}, {district}'
        )
        user.set_password(DEMO_PASSWORD)
        user.save()
        joined = self._moment(self.today - timedelta(days=self.rng.randint(370, 700)))
        User.objects.filter(pk=user.pk).update(created_at=joined)
        return user

    def _make_products(self):
        rows = [(category, row) for category, rows in LISTINGS.items() for row in rows]
        self.rng.shuffle(rows)
        products = []
        for i, (category, row) in enumerate(rows):
            (key, title, product_type, day_price, deposit, purchase_year,
             original_price, ownership, description) = row
            owner = self.people[i % len(self.people)]
            status = ('draft' if key in DRAFT_KEYS
                      else 'suspended' if key in SUSPENDED_KEYS else 'active')
            product = Product.objects.create(
                owner=owner,
                title=title,
                category=category,
                product_type=PRODUCT_TYPE_ALIASES.get(product_type, product_type),
                description=description,
                location=f'{owner.thana}, {owner.district}',
                security_deposit=Decimal(deposit),
                purchase_year=purchase_year,
                original_price=Decimal(original_price),
                ownership_history=ownership,
                status=status,
            )
            product.demo_key = key
            # One in six was listed in the last two weeks and has no history yet.
            age = self.rng.randint(0, 13) if i % 6 == 0 else self.rng.randint(60, 360)
            product.created_at = self._moment(self.today - timedelta(days=age))
            product.updated_at = product.created_at
            product.views_count = self.rng.randint(3, 60) + age * self.rng.randint(1, 4)
            Product.objects.filter(pk=product.pk).update(
                created_at=product.created_at,
                updated_at=product.updated_at,
                views_count=product.views_count,
            )
            self._make_tiers(product, day_price)
            self._make_images(product)
            self.booked[product.pk] = []
            products.append(product)
        return products

    def _make_tiers(self, product, day_price):
        tiers = [('day', day_price, 10)]
        if product.category not in DAY_ONLY_CATEGORIES:
            tiers.append(('week', round_price(day_price * 5.2), 4))
            tiers.append(('month', round_price(day_price * 14), 6))
        for unit, price, max_period in tiers:
            PricingTier.objects.create(
                product=product, duration_unit=unit, price=price, max_period=max_period,
            )

    def _make_images(self, product):
        paths = [f"demo/{photo['file']}" for photo in self.photos.get(product.demo_key, [])]
        paths = [path for path in paths if default_storage.exists(path)]
        for path in paths or [placeholder_image(product.demo_key, product.category)]:
            # Point at the shared file instead of copying it, so seeding again
            # does not pile up duplicates in media/.
            ProductImage.objects.create(product=product, image=path)

    # ---- rentals ----

    def _make_rentals(self):
        people = self.people
        settled = [p for p in self.active if (self.today - p.created_at.date()).days >= 60]
        popularity = {p.pk: self.rng.random() ** 2 + 0.1 for p in settled}

        # Past: every person has rented three or four things, popular items more often.
        for person in people:
            for _ in range(self.rng.randint(3, 4)):
                self._past_rental(person, settled, popularity)

        # Now: everyone has one booking under way or coming up.
        for i, person in enumerate(people):
            if i % 3 == 0:
                self._current_rental(person, 'in_progress', -self.rng.randint(1, 3))
            else:
                self._current_rental(person, 'accepted', self.rng.randint(2, 20))

        # Waiting: every owner has a request to answer.
        for i, person in enumerate(people):
            mine = [p for p in self.active if p.owner_id == person.pk]
            self._request(mine, people[(i + 7) % len(people)])

        # Declined and called off.
        for i in range(12):
            for outcome in ('rejected', 'cancelled'):
                renter = self.rng.choice(people)
                rental = self._request(self.active, renter)
                if rental:
                    rental.transition(
                        outcome, rental.owner if outcome == 'rejected' else renter,
                    )
                    self._backdate(rental, rental.created_at)

    def _choose_duration(self, product):
        if product.demo_key in MONTHLY_KEYS:
            return self.rng.randint(1, 2), 'month'
        if product.category not in DAY_ONLY_CATEGORIES and self.rng.random() < 0.2:
            return self.rng.randint(1, 2), 'week'
        return self.rng.choice([1, 2, 2, 3, 3, 4, 5]), 'day'

    def _is_free(self, product, start, end):
        return all(end < s or start > e for s, e in self.booked[product.pk])

    def _create_rental(self, product, renter, start, duration, unit):
        purpose, note = self.rng.choice(RENTAL_NOTES)
        unit_price = Decimal(product.pricing_tiers.get(duration_unit=unit).price)
        base_cost = unit_price * duration
        service_fee = (base_cost * settings.SERVICE_FEE_RATE).quantize(Decimal('0.01'))
        end = compute_end_date(start, duration, unit)
        rental = Rental.objects.create(
            product=product,
            owner=product.owner,
            renter=renter,
            start_date=start,
            end_date=end,
            duration=duration,
            duration_unit=unit,
            unit_price=unit_price,
            base_cost=base_cost,
            service_fee=service_fee,
            owner_payout=base_cost - service_fee,
            security_deposit=product.security_deposit,
            purpose=purpose,
            notes=note,
            status='pending',
            status_history=[{
                'status': 'pending',
                'timestamp': timezone.now().isoformat(),
                'actor_id': str(renter.pk),
                'note': '',
            }],
        )
        self.booked[product.pk].append((start, end))
        return rental

    def _past_rental(self, renter, products, popularity):
        choices = [p for p in products if p.owner_id != renter.pk]
        weights = [popularity[p.pk] for p in choices]
        for _ in range(30):
            product = self.rng.choices(choices, weights)[0]
            duration, unit = self._choose_duration(product)
            listed_days = (self.today - product.created_at.date()).days
            start = self.today - timedelta(days=self.rng.randint(5, listed_days - 5))
            end = compute_end_date(start, duration, unit)
            if end < self.today - timedelta(days=1) and self._is_free(product, start, end):
                break
        else:
            return
        rental = self._create_rental(product, renter, start, duration, unit)
        rental.transition('accepted', product.owner)
        rental.transition('in_progress', self.ops)
        self._pay(rental, settled=True)
        rental.transition('completed', self.ops)
        self._backdate(rental, self._moment(start - timedelta(days=self.rng.randint(2, 4))))
        self._review(rental)

    def _current_rental(self, renter, status, start_offset):
        products = [p for p in self.active
                    if p.owner_id != renter.pk and p.demo_key not in MONTHLY_KEYS]
        start = self.today + timedelta(days=start_offset)
        for _ in range(30):
            product = self.rng.choice(products)
            duration = self.rng.randint(4, 7)
            end = compute_end_date(start, duration, 'day')
            requested = min(start, self.today) - timedelta(days=self.rng.randint(1, 3))
            if requested > product.created_at.date() and self._is_free(product, start, end):
                break
        else:
            return
        rental = self._create_rental(product, renter, start, duration, 'day')
        rental.transition('accepted', product.owner)
        if status == 'in_progress':
            rental.transition('in_progress', self.ops)
            self._pay(rental, settled=False)
        self._backdate(rental, self._moment(requested))

    def _request(self, products, renter):
        """A pending request for a free slot in the coming weeks."""
        products = [p for p in products if p.owner_id != renter.pk]
        for _ in range(30):
            product = self.rng.choice(products)
            duration, unit = self._choose_duration(product)
            start = self.today + timedelta(days=self.rng.randint(3, 30))
            if self._is_free(product, start, compute_end_date(start, duration, unit)):
                break
        else:
            return None
        rental = self._create_rental(product, renter, start, duration, unit)
        asked = max(self._moment(self.today - timedelta(days=self.rng.randint(0, 4))),
                    product.created_at)
        self._backdate(rental, asked)
        rental.created_at = asked
        return rental

    def _pay(self, rental, settled):
        """Rent and deposit at handover; payout and deposit refund once it is back."""
        method = self.rng.choice(['bkash', 'bkash', 'nagad', 'cash', 'bank'])
        rows = [('rent_collected', rental.base_cost),
                ('deposit_collected', rental.security_deposit)]
        if settled:
            rows += [('deposit_returned', rental.security_deposit),
                     ('owner_payout', rental.owner_payout)]
        for record_type, amount in rows:
            PaymentRecord.objects.create(
                rental=rental, record_type=record_type, amount=amount, method=method,
                recorded_by=self.ops,
            )

    def _backdate(self, rental, requested):
        """Spread the history over the real timeline instead of 'all just now'."""
        handover = self._moment(rental.start_date, 9, 12)
        returned = self._moment(rental.end_date, 15, 20)
        when = {
            'pending': requested,
            'accepted': requested + timedelta(hours=self.rng.randint(1, 10)),
            'in_progress': handover,
            'completed': returned,
        }
        answered = requested + timedelta(hours=self.rng.randint(2, 20))
        previous, now = requested, timezone.now()
        for entry in rental.status_history:
            # In order, and never in the future (an answer given late tonight).
            previous = max(previous, min(when.get(entry['status'], answered), now))
            entry['timestamp'] = previous.isoformat()
        Rental.objects.filter(pk=rental.pk).update(
            created_at=requested,
            updated_at=previous,
            status_history=rental.status_history,
        )
        for record in rental.payment_records.all():
            at_handover = record.record_type in ('rent_collected', 'deposit_collected')
            PaymentRecord.objects.filter(pk=record.pk).update(
                created_at=handover if at_handover else returned,
            )

    def _review(self, rental):
        """Most finished rentals are reviewed; the rest show up as 'pending review'."""
        pool = CATEGORY_REVIEWS[rental.product.category] + self.rng.sample(GENERAL_REVIEWS, 3)
        sides = [
            (0.85, rental.renter, rental.owner, 'renter_to_owner', pool),
            (0.70, rental.owner, rental.renter, 'owner_to_renter', OWNER_REVIEWS),
        ]
        for chance, reviewer, reviewee, direction, texts in sides:
            if self.rng.random() > chance:
                continue
            used = set(Review.objects.filter(product=rental.product)
                       .values_list('comment', flat=True))
            rating, comment = self.rng.choice([t for t in texts if t[1] not in used] or texts)
            review = Review.objects.create(
                rental=rental, reviewer=reviewer, reviewee=reviewee,
                product=rental.product, direction=direction,
                rating=rating, comment=comment,
            )
            written = self._moment(rental.end_date + timedelta(days=self.rng.randint(0, 3)))
            Review.objects.filter(pk=review.pk).update(created_at=written)

    def _make_unavailable_periods(self):
        """Some owners keep their item for themselves for a few days."""
        for product in self.rng.sample(self.active, 25):
            start = self.today + timedelta(days=self.rng.randint(5, 40))
            end = start + timedelta(days=self.rng.randint(1, 5))
            if self._is_free(product, start, end):
                UnavailablePeriod.objects.create(
                    product=product, date=start, is_range=True,
                    range_start=start, range_end=end,
                )

    def _print_summary(self):
        demo_users = User.objects.filter(phone_number__in=seeded_phones())
        products = Product.objects.filter(owner__in=demo_users)
        rentals = Rental.objects.filter(owner__in=demo_users)
        reviews = Review.objects.filter(reviewer__in=demo_users)
        placeholders = ProductImage.objects.filter(image__startswith='demo/placeholder-').count()

        self.stdout.write(self.style.SUCCESS('\n✓ Demo data seeded successfully!\n'))
        rows = [('Users', demo_users.count()), ('Listings', products.count())]
        rows += [(f'  {category}', products.filter(category=category, status='active').count())
                 for category in LISTINGS]
        rows += [('Rentals', rentals.count())]
        rows += [(f'  {status}', rentals.filter(status=status).count()) for status in (
            'pending', 'accepted', 'in_progress', 'completed', 'rejected', 'cancelled')]
        rows += [('Reviews', reviews.count())]
        for label, value in rows:
            self.stdout.write(f'  {label:<28}{value:>5}')
        if placeholders:
            self.stdout.write(self.style.WARNING(
                f'\n{placeholders} listings use a placeholder picture. '
                'Run `manage.py fetch_demo_photos`, then seed again.'
            ))
        self.stdout.write(f'\nDemo logins (password: {DEMO_PASSWORD}):')
        self.stdout.write(f'  {SEED_PHONE_PREFIX}01 to {SEED_PHONE_PREFIX}{len(PEOPLE):02d}')
        self.stdout.write(f'  {PARTNER_PHONE}  Bhara Official (partner)')
        self.stdout.write(f'  {OPS_PHONE}  Bhara Ops (staff)')
