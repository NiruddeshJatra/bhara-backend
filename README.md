<div align="center">

# 🏷️ Bhara Backend

**Peer-to-peer rental marketplace API for Bangladesh — list what you own, rent what you need.**

[![Django](https://img.shields.io/badge/Django-6.0-092E20?logo=django&logoColor=white)](https://www.djangoproject.com/)
[![DRF](https://img.shields.io/badge/DRF-3.x-A30000?logo=django&logoColor=white)](https://www.django-rest-framework.org/)
[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Celery](https://img.shields.io/badge/Celery-Redis-37814A?logo=celery&logoColor=white)](https://docs.celeryq.dev/)
[![Tests](https://img.shields.io/badge/tests-197%20passing-brightgreen)](#-testing)
[![License](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

[Live site](https://bhara.xyz) · [API base](https://api.bhara.xyz) · [Spec](docs/bhara_rebuild_spec.md) · [Installation](docs/INSTALLATION.md) · [Progression log](PROGRESSION.md)

</div>

---

## 📖 Overview

Bhara ("ভাড়া" — *rent*) is a peer-to-peer rental marketplace. Someone owns a DSLR, a projector, a
camping tent, a drone; someone else needs it for three days. Bhara is the layer in between.

This repository is the **backend**: a Django REST API that handles phone-based authentication with
OTP, item listings with multi-tier pricing, the full rental lifecycle (request → accept → in
progress → completed), money settlement with an append-only payment ledger, two-way reviews, and an
operations dashboard for staff.

Two things drive the design:

1. **The rental state machine is the source of truth.** Status is never assigned directly — every
   move goes through `Rental.transition()`, validated against a single transition matrix, with the
   row locked and re-read so a stale object can't double-apply. Accepting a rental locks the product
   first, so two renters can never book the same dates.
2. **The platform stays in the middle.** Phone numbers never appear in rental API responses, pricing
   is snapshotted at request time (changing your price later can't rewrite a booking), and money is
   recorded as append-only `PaymentRecord` rows — corrections go in as offsetting entries, never
   edits.

Built spec-first from [`docs/bhara_rebuild_spec.md`](docs/bhara_rebuild_spec.md); 197 tests cover the
transition matrix, double-booking races, settlement guards, and auth hardening.

---

## 📸 Screenshots

<div align="center">

### Operations dashboard (Django admin + Jazzmin)
<img src="docs/screenshots/01-admin-dashboard.png" width="800" alt="Bhara admin dashboard" />

### Listings — status, category, and owner at a glance
<img src="docs/screenshots/02-listings-admin.png" width="800" alt="Product listings in admin" />

### Rentals — lifecycle status and settlement column
<img src="docs/screenshots/03-rentals-admin.png" width="800" alt="Rentals list filtered to completed" />

### Append-only payment ledger on a completed rental
<img src="docs/screenshots/04-payment-records.png" width="800" alt="Payment records inline showing rent, deposit and payout" />

### The API itself
<img src="docs/screenshots/05-api-response.png" width="800" alt="curl output of the listings endpoint" />

</div>

---

## 🛠 Tech Stack

| Layer | Choice |
|---|---|
| **Framework** | Django 6.0 + Django REST Framework |
| **Auth** | `djangorestframework-simplejwt` + `token_blacklist` (JWT access + httpOnly refresh cookie, rotation on refresh) |
| **Database** | PostgreSQL (production) · SQLite (development) |
| **Cache / lockouts** | Redis (`django-redis`) · LocMemCache in dev |
| **Async tasks** | Celery with Redis broker — OTP SMS, owner rental-request SMS |
| **Filtering** | `django-filter` — availability, price range, duration unit, search |
| **Media storage** | Local (dev) · S3 / Cloudflare R2 via `django-storages` + `boto3` (prod) |
| **Static files** | WhiteNoise (`CompressedManifestStaticFilesStorage`) |
| **Images** | Pillow — compression + validation before any DB write |
| **SMS** | Alpha SMS (POST, so OTPs never land in proxy logs) |
| **Admin UI** | Jazzmin |
| **Testing** | pytest + pytest-django (197 tests) |

---

## ✨ Features

### 🔐 Authentication & Trust
- Phone-number signup with OTP → single-use ephemeral JWT → account creation.
- Password reset over the same OTP flow.
- Refresh-token **rotation**: the incoming refresh is blacklisted, a fresh one is issued.
- Brute-force defenses: timing-safe OTP comparison (`hmac.compare_digest`), 5-attempt OTP lockout,
  login lockout (5 fails → 15 min), per-IP throttles on login (10/min) and OTP requests (20/day).
- Per-phone SMS caps (per minute and 5/day) so nobody can run up the SMS bill.
- Three trust levels — `unverified`, `verified`, `partner`. Only users who completed their profile
  and cleared `unverified` can transact.

### 📦 Listings
- Products with images (auto-compressed to 1200×900, q=85), categories, and location.
- **Multi-tier pricing**: per day / week / month, each with its own max period.
- Availability filtering that accounts for owner-blocked periods *and* live accepted/in-progress
  rentals — a booked item doesn't show up as free.
- Search, price range, duration unit, and ordering filters; owner-only edit/delete, blocked while a
  rental is active.
- Draft / active / suspended statuses — direct publish, no approval queue.

### 🔄 Rentals
- Full lifecycle: `pending → accepted → in_progress → completed`, plus `rejected` and `cancelled`.
- Every move validated against one transition matrix with role checks (owner vs renter).
- **Double-booking guard**: accepting locks the product row; overlapping accepted/in-progress
  rentals are rejected, overlapping pending requests are auto-rejected with a note.
- **Pricing snapshot** at request time — unit price, base cost, service fee (20%), owner payout,
  and security deposit are frozen.
- Documentation photos from either party, tagged with who uploaded them.
- Owner gets an SMS when a request arrives (fired on commit, retried 3×).
- Renter and owner phone numbers are never in rental responses.

### 💰 Settlement
- Append-only `PaymentRecord` ledger: rent collected, deposit collected, deposit returned, deposit
  withheld, owner payout.
- Completion is **guarded**: a rental can't reach `completed` unless rent collected ≥ base cost, the
  deposit balances (collected == returned + withheld), and an owner payout record exists. Each
  missing piece raises its own error message.

### ⭐ Reviews
- One review per rental per participant; direction and reviewee are derived server-side, never
  trusted from the client.
- Ratings re-aggregate atomically on save — product average for renter→owner reviews, user average
  for all of them.
- Public read endpoints per product and per user; a `pending` endpoint tells you which completed
  rentals still owe a review.

### 🩺 Operations
- Jazzmin admin with transition actions, suspend/re-activate, inline images, pricing tiers, and an
  add-only payment inline (`recorded_by` auto-set).
- `/api/health/` — plain Django view (no DRF, no auth, no throttle) probing DB and cache; 200 `ok`
  or 503 with the failing component.
- `python manage.py seed_demo` — 15 users, 32 products, 16 rentals across every status, reviews and
  payment records included. `--wipe` removes exactly what it created.

---

## 📦 Dependencies

**Runtime** (`requirements.txt`)

| Package | Used for |
|---|---|
| `Django>=5.0` | Framework (project runs on 6.0) |
| `djangorestframework` | ViewSets, serializers, permissions |
| `djangorestframework-simplejwt` | JWT auth + token blacklist |
| `django-redis` | Redis cache backend (lockouts, OTP state, used-JTI) |
| `django-cors-headers` | CORS for the web/app frontend |
| `django-filter` | `ProductFilter` — availability, price, search |
| `django-storages[s3]` + `boto3` | S3 / Cloudflare R2 media storage |
| `celery` + `redis` | Async SMS delivery and retries |
| `Pillow` | Image compression and validation |
| `PyJWT` | Ephemeral signup / reset tokens |
| `python-dateutil` | Rental date math |
| `requests` | Alpha SMS HTTP client |
| `python-decouple` | `.env` configuration |
| `psycopg2-binary` | PostgreSQL driver |
| `whitenoise` | Static file serving under gunicorn |
| `django-jazzmin` | Admin UI theme |

**Development** (`requirements-dev.txt`) — pytest, pytest-django, coverage tooling.

---

## 🚀 Run It Locally

**Prerequisites:** Python 3.11+, Git, and Docker (for Redis) — or a local Redis install.
Development runs on SQLite, so PostgreSQL is optional until you deploy.

```bash
# 1. Clone
git clone https://github.com/NiruddeshJatra/bhara-backend.git
cd bhara-backend

# 2. Virtualenv
python -m venv venv
venv\Scripts\activate          # Windows
source venv/bin/activate       # macOS / Linux

# 3. Dependencies
pip install -r requirements.txt
pip install -r requirements-dev.txt

# 4. Environment
cp .env.example .env           # defaults are dev-safe; SMS and S3 stay off

# 5. Redis (for Celery; dev runs tasks eagerly, so this is optional)
docker-compose up -d

# 6. Database
python manage.py migrate

# 7. Demo data — 15 users, 32 products, 16 rentals, reviews, payments
python manage.py seed_demo

# 8. Admin login
python manage.py createsuperuser

# 9. Run
python manage.py runserver
```

Django reads `DJANGO_SETTINGS_MODULE=core.settings.development` by default. To be explicit:

```bash
python manage.py runserver --settings=core.settings.development
```

Then open:

- API root — <http://127.0.0.1:8000/api/listings/>
- Health probe — <http://127.0.0.1:8000/api/health/>
- Admin — <http://127.0.0.1:8000/admin/>

**Celery worker** (separate terminal; only needed if you set `CELERY_TASK_ALWAYS_EAGER = False`):

```bash
celery -A core worker --loglevel=info
```

### Development shortcuts

- **OTP is always `111111`** while `DEBUG=True`. No SMS is sent.
- **Demo accounts** seeded by `seed_demo` all use password `demo1234`, phones `01700000001`
  through `01700000013`, plus a staff account at `01700000098`.
- Longer setup notes (PostgreSQL, production env vars): [`docs/INSTALLATION.md`](docs/INSTALLATION.md).

---

## 🔌 API Endpoints

| Method | URL | Auth | Description |
|--------|-----|------|-------------|
| `POST` | `/api/auth/signup/request-otp/` | — | Send OTP to phone |
| `POST` | `/api/auth/signup/verify-otp/` | — | Verify OTP → ephemeral token |
| `POST` | `/api/auth/signup/complete/` | Ephemeral JWT | Create account |
| `POST` | `/api/auth/login/` | — | Login → access token + refresh cookie |
| `POST` | `/api/auth/logout/` | Auth | Blacklist refresh + clear cookie |
| `POST` | `/api/auth/password/reset/request-otp/` | — | Password reset OTP |
| `POST` | `/api/auth/password/reset/verify-otp/` | — | Verify → ephemeral token |
| `POST` | `/api/auth/password/reset/complete/` | Ephemeral JWT | Set new password |
| `POST` | `/api/auth/token/refresh/` | Refresh cookie | Rotate refresh token |
| `GET` | `/api/users/profile/` | Auth | Read profile |
| `PATCH` | `/api/users/profile/step1/` | Auth | Profile step 1 |
| `POST` | `/api/users/profile/step2/` | Auth | Identity documents |
| `GET` `POST` | `/api/listings/` | — / Auth | Browse active products · create listing |
| `GET` `PUT` `PATCH` `DELETE` | `/api/listings/{id}/` | — / Owner | Retrieve · update · delete |
| `GET` | `/api/listings/my_products/` | Auth | Owner's listings, all statuses |
| `POST` | `/api/rentals/` | Auth (renter) | Create rental request |
| `GET` | `/api/rentals/my-rentals/` | Auth | Rentals where I'm the renter |
| `GET` | `/api/rentals/my-listings-rentals/` | Auth | Rentals where I'm the owner |
| `GET` | `/api/rentals/{id}/` | Participant / Staff | Detail + payments + settlement |
| `POST` | `/api/rentals/{id}/accept/` | Owner | `pending → accepted` |
| `POST` | `/api/rentals/{id}/reject/` | Owner | `pending → rejected` |
| `POST` | `/api/rentals/{id}/cancel/` | Renter | → `cancelled` |
| `GET` `POST` | `/api/rentals/{id}/photos/` | Participant / Staff | Documentation photos |
| `POST` | `/api/reviews/` | Auth | Submit review |
| `GET` | `/api/reviews/?product={id}` | — | Public reviews for a product |
| `GET` | `/api/reviews/?user={id}` | — | Reviews received by a user |
| `GET` | `/api/reviews/pending/` | Auth | Completed rentals awaiting my review |
| `GET` | `/api/health/` | — | DB + cache liveness probe |

Every response uses the same envelope:

```json
{ "success": true, "message": "", "data": { } }
```

Paginated endpoints put `{count, next, previous, results}` inside `data` (20 per page, max 80).

---

## 🧪 Testing

```bash
pytest                 # all 197 tests
pytest users/          # 72 auth tests
pytest listings/       # 30 listings tests
pytest rentals/        # 62 rentals tests
pytest reviews/        # 21 reviews tests
pytest -x -v           # stop at first failure, verbose
```

> ⚠️ Tests run against the local development SQLite file (`conftest.py` no-ops `django_db_setup`).
> Never run two pytest invocations at the same time. A full run takes about 9 minutes.

Coverage:

```bash
pytest --cov=. --cov-report=html
```

---

## 🗂 Project Layout

```
core/          settings (base/development/production), response envelope,
               pagination, health view, celery app, seed_demo command
users/         custom User model, all auth views, profile endpoints, 72 tests
listings/      Product, ProductImage, PricingTier, UnavailablePeriod,
               availability filters, admin, 30 tests
rentals/       state machine, Rental, RentalPhoto, PaymentRecord,
               8 endpoints, admin actions, 62 tests
reviews/       Review model, aggregation, 4 endpoints, 21 tests
services/      otp.py (create/verify + lockout), sms.py (Alpha SMS)
celery_tasks/  async OTP and owner-notification SMS
docs/          rebuild spec, auth spec, installation guide, screenshots
```

---

## 🔗 Links

- 🌐 **Live site** — <https://bhara.xyz>
- 🔌 **API base** — <https://api.bhara.xyz>
- 💻 **Repository** — <https://github.com/NiruddeshJatra/bhara-backend>
- 📋 **Rebuild spec** — [`docs/bhara_rebuild_spec.md`](docs/bhara_rebuild_spec.md)
- 🔐 **Auth spec** — [`docs/bhara_auth_instructions.md`](docs/bhara_auth_instructions.md)
- ⚙️ **Installation guide** — [`docs/INSTALLATION.md`](docs/INSTALLATION.md)
- 📈 **Change history** — [`PROGRESSION.md`](PROGRESSION.md)
- 🧠 **Engineering conventions** — [`CLAUDE.md`](CLAUDE.md)
- 📄 **License** — [`LICENSE`](LICENSE) (MIT)
