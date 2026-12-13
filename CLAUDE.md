# bhara-backend — Project Brain

## What This Is

Django REST API backend for Bhara — a peer-to-peer rental marketplace. Users list items, others rent them; the platform handles auth, listings, rentals, and payments. Built spec-first from `bhara_rebuild_spec.md`.

## Stack

- **Python / Django 6.0** — ORM, migrations, settings
- **Django REST Framework** — ViewSets, serializers, permissions
- **djangorestframework-simplejwt** + **token_blacklist** — JWT auth with refresh rotation
- **django-filter** — ProductFilter for availability/price/search filtering
- **Celery + Redis** — async tasks (OTP SMS delivery, owner rental-request SMS)
- **whitenoise** — static file serving in production (admin CSS/JS from gunicorn)
- **django-storages[s3] / boto3** — S3/R2 media storage (production)
- **Pillow** — image compression/validation
- **pytest-django** — test runner (`conftest.py` + `pytest.ini`)

## File Structure

```
core/
├── settings/
│   ├── base.py          ← shared settings; SERVICE_FEE_RATE = Decimal('0.20')
│   ├── development.py   ← DEBUG=True, LocMemCache, SQLite
│   └── production.py    ← ALLOWED_HOSTS must be set explicitly; CORS_ALLOWED_ORIGINS; CONN_MAX_AGE=60
│   └── pythonanywhere.py ← free demo host: SQLite + local media copied from a dev machine, LocMemCache, eager Celery, no SMS, DEMO_FIXED_OTP; reached through Vercel rewrites on bhara.xyz (/api, /media) so the Strict refresh cookie stays first-party. Deps in requirements-pythonanywhere.txt
├── responses.py         ← SINGLE SOURCE for {success, message, data} envelope
├── pagination.py        ← StandardResultsSetPagination + paginated_success_response (shared by all apps)
├── urls.py              ← root URL conf; api/auth/, api/users/, api/listings/, api/rentals/
├── celery.py            ← Celery app instance
services/
├── otp.py               ← OTP create/verify with hmac.compare_digest + brute-force lockout
└── sms.py               ← AlphaSMS via POST (not GET — prevents proxy log leakage)
users/
├── models.py            ← custom User; can_transact() = profile_completed + trust_level != 'unverified'
├── views.py             ← all auth views; imports success_response/error_response from core.responses
├── urls/auth.py         ← /api/auth/ routes
├── urls/users.py        ← /api/users/ routes
└── tests/               ← 72 auth tests (OTP brute-force, SMS caps, lockout TTL, token rotation, ephemeral token reuse)
listings/
├── models.py            ← Product, ProductImage, PricingTier, UnavailablePeriod
├── constants.py         ← CATEGORY_CHOICES, STATUS_CHOICES = [draft, active, suspended]
├── serializers.py       ← image compression in validate_images() (OUTSIDE transaction)
├── filters.py           ← ProductFilter; availability filter via Q-exclude (incl. accepted/in_progress rentals)
├── services.py          ← get_blocked_dates(product, start=None, end=None) → set of dates; window args push overlap filter into SQL
├── admin.py             ← ProductAdmin; suspend/re-activate actions; image + pricing tier inlines
├── views.py             ← ProductViewSet; no caching; F() for views_count
├── urls.py              ← DefaultRouter at api/listings/
└── tests/               ← 32 listings tests (visibility, create validation, availability + category/search filters, category_counts, perf regressions)
rentals/
├── state_machine.py     ← ALLOWED_TRANSITIONS dict + TransitionError + get_actor_role + role_matches (§4.2)
├── models.py            ← Rental (transition() method), RentalPhoto (uploaded_by), PaymentRecord (append-only)
├── serializers.py       ← RentalCreateSerializer (all §4.4 create guards), RentalDetailSerializer (settlement block)
├── views.py             ← RentalViewSet — 8 endpoints per §4.5; never sets rental.status directly
├── urls.py              ← DefaultRouter at api/rentals/
├── admin.py             ← RentalAdmin; transition actions; PaymentRecord add-only inline (recorded_by auto-set)
├── migrations/
└── tests/               ← 62 tests (transition matrix, double-booking, §5.3, snapshot, photos, query counts, stale-instance, phone privacy, owner SMS)
reviews/
├── models.py            ← Review (UUID pk, UniqueConstraint rental+reviewer); _recompute_ratings() on save
├── serializers.py       ← ReviewCreateSerializer (server-derives direction/reviewee); ReviewSerializer
├── views.py             ← ReviewViewSet — create/list/pending; list is AllowAny; pending requires auth and lists only rentals still inside the 30-day review window (same `check_review_window()` the create serializer uses)
├── urls.py              ← DefaultRouter at api/reviews/
├── admin.py             ← ReviewAdmin; list+delete only; has_change_permission=False
├── migrations/
└── tests/               ← 22 tests (creation rules, aggregation math, list filtering, pending + window)
celery_tasks/
├── users.py             ← send_otp_task (async SMS delivery)
└── rentals.py           ← send_rental_request_sms (owner notified on new rental request; retry×3)
core/
├── views.py             ← health() plain Django view — DB + cache probe; no DRF/auth/throttle
├── management/commands/
│   ├── seed_demo.py         ← demo data (~40 users, ~150 listings, 250+ rentals in every status, reviews); DEBUG only; rerun replaces demo data; --wipe removes it
│   └── fetch_demo_photos.py ← downloads the freely licensed photos in core/demo_data/photos.json into media/demo/
├── demo_data/           ← listings.py, people.py, reviews.py, photos.json (copy + photo manifest for seed_demo)
└── tests/test_seed_demo.py
docs/DEMO_PHOTO_CREDITS.md ← author + licence for every demo photo (needs a visible link if the site goes public)
docs/
├── bhara_rebuild_spec.md     ← full rebuild spec (§1–§9)
├── bhara_auth_instructions.md ← auth module spec (still authoritative for auth)
└── INSTALLATION.md           ← setup instructions
pyrightconfig.json       ← points Pyright to venv (venvPath + venv keys)
```

## API Endpoints

| Method | URL | Auth | Description |
|--------|-----|------|-------------|
| POST | `/api/auth/otp/request/` | None | Send OTP to phone (signup or password reset, by purpose) |
| POST | `/api/auth/otp/verify/` | None | Verify OTP → ephemeral token |
| POST | `/api/auth/signup/complete/` | Ephemeral JWT | Create account |
| POST | `/api/auth/login/` | None | Login → access + refresh cookie |
| POST | `/api/auth/logout/` | Auth | Blacklist + clear cookie |
| POST | `/api/auth/password-reset/complete/` | Ephemeral JWT | Set new password |
| GET/PATCH | `/api/users/profile/` | Auth | Profile; PATCH full_name is refused once the user has completed a rental |
| POST | `/api/users/profile/step1/`, `/step2/` | Auth | Profile details / verification documents |
| POST | `/api/auth/token/refresh/` | Refresh cookie | Rotate refresh token |
| GET/POST | `/api/listings/` | None/Auth | List active products / create listing |
| GET | `/api/listings/{id}/` | None | Retrieve active product |
| PUT/PATCH | `/api/listings/{id}/` | Owner | Update listing |
| DELETE | `/api/listings/{id}/` | Owner | Delete listing |
| GET | `/api/listings/my_products/` | Auth | Owner's listings (all statuses) |
| GET | `/api/listings/category_counts/` | None | Active listing count per category |
| POST | `/api/rentals/` | Auth (renter) | Create rental request |
| GET | `/api/rentals/my-rentals/` | Auth | Rentals where I'm renter |
| GET | `/api/rentals/my-listings-rentals/` | Auth | Rentals where I'm owner |
| GET | `/api/rentals/{id}/` | Participant/Staff | Detail + payment_records + settlement |
| POST | `/api/rentals/{id}/accept/` | Owner | pending → accepted |
| POST | `/api/rentals/{id}/reject/` | Owner | pending → rejected |
| POST | `/api/rentals/{id}/cancel/` | Renter | → cancelled |
| GET/POST | `/api/rentals/{id}/photos/` | Participant/Staff | Rental documentation photos |
| POST | `/api/reviews/` | Auth | Submit review (direction + reviewee derived server-side) |
| GET | `/api/reviews/?product={id}` | None | Public: renter_to_owner reviews for a product |
| GET | `/api/reviews/?user={id}` | None | Public: reviews received by a user |
| GET | `/api/reviews/pending/` | Auth | My completed rentals awaiting my review |
| GET | `/api/health/` | None | DB + cache liveness probe; 200 ok / 503 error+component |

## Key Conventions

- **Response envelope**: always use `success_response()` / `error_response()` from `core/responses.py`. Never construct `Response({'success': ...})` inline in views.
- **Ephemeral tokens**: `authentication_classes=[]` required on views that consume ephemeral tokens (prevents SessionAuthentication CSRF 403). Views: `SignupCompleteView`, `PasswordResetCompleteView`.
- **Single-use JTI**: after consuming an ephemeral token, call `_mark_jti_used(jti)` immediately. Check `cache.get(f'used_jti:{jti}')` on decode.
- **OTP brute-force**: `otp_attempts:{purpose}:{phone}` in cache; locked at 5 fails. `hmac.compare_digest` for timing-safe comparison.
- **SMS caps**: `sms_cap:minute:{phone}` (TTL 60s) + `sms_cap:day:{phone}` (TTL 86400s), day limit = 5.
- **Login lockout TTL guard**: `cache.ttl(key) if hasattr(cache, 'ttl') else settings.LOGIN_LOCKOUT_SECONDS` — LocMemCache has no `.ttl()`.
- **Token rotation**: blacklist incoming refresh → `RefreshToken.for_user(user)` → set new cookie. Never reuse.
- **Image compression**: in `validate_images()` serializer method, OUTSIDE any DB transaction (spec §3.1). Uses `compress_image(1200×900, q=85)`.
- **Product status default = 'active'**: direct publish — no pre-approval queue.
- **`has_blocking_rentals()`**: guarded by `apps.is_installed('rentals')` so listings tests pass before rentals app exists.
- **`can_transact()`**: checked in `ProductViewSet.perform_create` — returns 403 if false.
- **CheckConstraint** uses `condition=` in Django 6.0 (not `check=` — that's Django 5.x).
- **`django_filters`**: in `INSTALLED_APPS`. ProductFilter uses `django_filters.FilterSet`.
- **F() for views_count**: `Product.objects.filter(pk=pk).update(views_count=F('views_count') + 1)` — skips owner's own views.
- **Pagination**: `StandardResultsSetPagination` in `core/pagination.py` (`page_size=20`, `max_page_size=80`) — single source, do NOT redefine per app. Paginated list endpoints (listings list/my_products, rentals my-rentals/my-listings-rentals, reviews list/pending) return `data = {count, next, previous, results}`. Use `paginated_success_response(viewset, qs, serializer_class)` for GenericViewSet actions.
- **Composite indexes**: `Rental` has `(product, status, start_date, end_date)` + `(renter, status)` + `(owner, status)`; `Product` has `(status, -created_at)`; `Review` has `(product, direction)`. Add to `Meta.indexes` — keep migrations in sync.
- **Transition saves**: `Rental._apply()` and auto-reject use `save(update_fields=['status', 'status_history', 'updated_at'])` — never full-row save inside the accept lock. Auto-reject uses `bulk_update` (sets `updated_at` manually — `bulk_update` skips `auto_now`).
- **Transition status re-check**: every `Rental.transition()` runs in `atomic()` with the rental row `select_for_update`-locked and `status` re-read before validation — a stale in-memory instance raises `TransitionError` instead of double-applying. Lock order is always product → rental (accept locks product first); never lock the reverse.
- **Auth throttles**: `LoginRateThrottle` 10/min/IP on login (bounds password spraying + victim-lockout DoS); `OTPDailyRateThrottle` 20/day/IP on OTP request (bounds SMS billing attacks — 3/min alone allowed 4,320 SMS/day/IP). Tests call `cache.clear()` in `setUp` so throttle history never leaks between tests.
- **Signup TOCTOU**: `create_user` wrapped in `try/except IntegrityError` → 400, not 500 — the unique constraint is the real guard, the `exists()` check is just UX.
- **Prod Redis must use `maxmemory-policy noeviction`** — eviction silently wipes lockout counters and used-JTI keys (disables brute-force protection, enables ephemeral-token replay).
- **Filter `distinct=True`**: `min_price`/`max_price`/`duration_unit` on ProductFilter join `pricing_tiers` — `distinct=True` required or products with several matching tiers duplicate.
- **`get_blocked_dates(product, start, end)`**: always pass the window when checking a specific date range — without it the product's entire rental history is fetched and expanded.
- **Rental list vs detail prefetch**: `payment_records` prefetched only for `retrieve` — `RentalListSerializer` never reads them. It does include `updated_at` (rental cards show "updated X ago").
- **Tests use a separate test database** — `conftest.py` only points `MEDIA_ROOT` at a temp folder and uses a fast password hasher. Still run one pytest invocation at a time. Suite takes ~3–4 min.
- **Demo data**: `python manage.py fetch_demo_photos` then `python manage.py seed_demo` (DEBUG only). Demo logins are `01700000001`–`01700000040` (+ `…98` staff, `…99` partner), password `demo1234`. Seeder touches only those exact phones (`seeded_phones()`), never other accounts in the `017000000XX` range, and never rentals a real account is part of.
- **Rental status transitions**: always call `rental.transition(new_status, actor, note='')` — never assign `rental.status` directly. `ALLOWED_TRANSITIONS` in `rentals/state_machine.py` is the single source of truth.
- **Pricing snapshot**: `unit_price`, `base_cost`, `service_fee`, `owner_payout`, `security_deposit` are frozen at create time from `PricingTier.price * duration`. Changing the tier afterward has no effect.
- **PaymentRecord is append-only**: no edit/delete in admin. Corrections go in as offsetting records. `recorded_by` auto-set to `request.user` in `RentalAdmin.save_formset`.
- **§5.3 completion guard**: `in_progress → completed` blocked unless rent_collected ≥ base_cost, deposit fully settled (collected == returned + withheld), and owner_payout record present. Each missing piece raises `TransitionError` with a specific message.
- **Double-booking guard**: `pending → accepted` wraps in `transaction.atomic()` + `Product.objects.select_for_update()`. Overlapping accepted/in_progress rentals raise `TransitionError`; overlapping pending requests are auto-rejected with note 'Auto-rejected: dates were booked'.
- **`has_completed_transactions()`**: uses `Q(renter=self) | Q(owner=self)` — Rental has no `user` field.
- **`success_response` / `error_response` `data` arg**: uses `{} if data is None else data` — NOT `data or {}`. An empty list `[]` is a valid response body; falsy-coercion would silently replace it with `{}`.
- **Review direction + reviewee**: always derived server-side in `ReviewCreateSerializer.validate()` from who the reviewer is. Client sends only `{rental_id, rating, comment}`.
- **Review aggregation**: `Review._recompute_ratings()` runs on every `save()`. renter_to_owner only updates `product.average_rating`; all reviews update `reviewee.average_rating`. Both via `aggregate(Avg)` + `.update()` — atomic, no SELECT then SET.
- **Spec files moved to `docs/`**: `bhara_rebuild_spec.md`, `bhara_auth_instructions.md`, `INSTALLATION.md` are in `docs/` not root.
- **Rental party info**: serializers expose `renter_info`/`owner_info` = `{full_name, trust_level, average_rating}` via shared `_public_party()`. Phone numbers never in rental responses (counter-disintermediation).
- **Owner SMS on rental create**: `transaction.on_commit(lambda: send_rental_request_sms.delay(phone, title[:30]))` in `RentalCreateSerializer.create` — fires ONLY on create (not accept/reject). Task in `celery_tasks/rentals.py`.
- **STORAGES dict**: production uses `STORAGES = {'default': S3Boto3Storage, 'staticfiles': whitenoise.CompressedManifestStaticFilesStorage}` — not deprecated `DEFAULT_FILE_STORAGE`. R2-compatible: `AWS_S3_ENDPOINT_URL`, `AWS_S3_REGION_NAME='auto'`, `AWS_S3_SIGNATURE_VERSION='s3v4'`, `AWS_S3_CUSTOM_DOMAIN`.
- **Health view is plain Django**: `core/views.py:health` uses `django.http.JsonResponse` + `connection.ensure_connection()` + cache roundtrip. Do NOT wrap in DRF — it must be throttle-free and auth-free.
- **Phone numbers must be stored normalized (`01XXXXXXXXX`)**: only the serializer layer runs `validate_bd_phone` — `create_user` and the manager do NOT normalize. Any code creating users outside the API (e.g. `seed_demo`) must call `validate_bd_phone(phone)` itself, or the account is unreachable via login/reset (API normalizes the lookup to `01…`, stored `+880…` never matches). `seed_demo`'s `SEED_PHONE_PREFIX` is the normalized `017000000`.

## Settings Structure

- `DJANGO_SETTINGS_MODULE=core.settings.development` (dev) / `core.settings.production` (prod)
- `SERVICE_FEE_RATE = Decimal('0.20')` in `base.py`
- `LOGIN_MAX_ATTEMPTS = 5`, `LOGIN_LOCKOUT_SECONDS = 900` in `base.py`
- `OTP_TTL_SECONDS = 300`, `OTP_DEBUG_VALUE = '111111'` in `base.py` — used when DEBUG or `DEMO_FIXED_OTP` (demo host only); production codes are random
- Production R2/S3: `AWS_S3_ENDPOINT_URL`, `AWS_S3_REGION_NAME` (default `auto`), `AWS_S3_CUSTOM_DOMAIN` in `.env`. When `AWS_S3_CUSTOM_DOMAIN` set, `MEDIA_URL=https://<domain>/`.

## Running Tests

```bash
pytest                        # all 205 tests (~3–4 min; never run two suites at once)
pytest users/                 # 72 auth tests
pytest listings/              # 32 listings tests
pytest rentals/               # 62 rentals tests (matrix, double-booking, §5.3, snapshot, photos, query counts, state re-check, phone privacy, owner SMS)
pytest reviews/               # 22 reviews tests (creation rules, aggregation, list, pending + window)
pytest core/                  # 17 seed_demo tests
pytest -x -v                  # stop on first failure, verbose
```

## Spec

Full rebuild spec in `docs/bhara_rebuild_spec.md`. Sections implemented so far:
- §2 — core/responses.py extraction ✅
- §3 — listings app (Product, images, pricing tiers, availability) ✅
- §4 — rentals app (Rental model, state machine, endpoints, double-booking guard) ✅
- §5 — PaymentRecord (append-only), settlement block in detail, §5.3 completion guard ✅
- §6 — Django admin (RentalAdmin + ProductAdmin) ✅
- §7 — reviews app (Review model, aggregation, 4 endpoints, admin) ✅
- §9 — auth hardening (brute-force, SMS caps, lockout TTL, token rotation, ephemeral JTI) ✅

## Skills Active

- `after-change` (global) — Update CLAUDE.md + PROGRESSION.md, commit, push. Trigger: "update docs and commit", "land these changes"
